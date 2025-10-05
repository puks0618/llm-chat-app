#!/bin/bash

echo "🚀 LLM Chat Setup Script"
echo "========================"
echo ""

# Check if Ollama is installed
if ! command -v ollama &> /dev/null; then
    echo "❌ Ollama is not installed. Please install it first:"
    echo "   brew install ollama"
    exit 1
fi

echo "✓ Ollama is installed"

# Check if MySQL is running
if ! command -v mysql &> /dev/null; then
    echo "❌ MySQL is not installed. Please install it first:"
    echo "   brew install mysql"
    exit 1
fi

echo "✓ MySQL is installed"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    exit 1
fi

echo "✓ Python 3 is installed"

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed"
    exit 1
fi

echo "✓ Node.js is installed"
echo ""

# Create database
echo "📊 Setting up MySQL database..."
read -p "Enter MySQL root password: " -s MYSQL_PASSWORD
echo ""

mysql -u root -p"$MYSQL_PASSWORD" -e "CREATE DATABASE IF NOT EXISTS llm_chat CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;" 2>/dev/null

if [ $? -eq 0 ]; then
    echo "✓ Database created successfully"
else
    echo "❌ Failed to create database. Please check your MySQL credentials."
    exit 1
fi

echo ""

# Backend setup
echo "🔧 Setting up Backend..."
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
if [ ! -f .env ]; then
    cp .env.example .env
    # Update DATABASE_URL with the provided password
    sed -i '' "s/password/$MYSQL_PASSWORD/g" .env
    echo "✓ Created .env file"
fi

cd ..
echo "✓ Backend setup complete"
echo ""

# Frontend setup
echo "🎨 Setting up Frontend..."
cd frontend

npm install

cd ..
echo "✓ Frontend setup complete"
echo ""

# Ollama setup
echo "🤖 Setting up Ollama..."
echo "Starting Ollama service in the background..."

# Check if Ollama is already running
if pgrep -x "ollama" > /dev/null; then
    echo "✓ Ollama is already running"
else
    nohup ollama serve > /dev/null 2>&1 &
    sleep 2
    echo "✓ Ollama service started"
fi

# Pull the model
echo "Pulling llama3.1 model (this may take a while)..."
ollama pull llama3.1

if [ $? -eq 0 ]; then
    echo "✓ Model pulled successfully"
else
    echo "⚠️  Failed to pull model. Please run 'ollama pull llama3.1' manually"
fi

echo ""
echo "✅ Setup Complete!"
echo ""
echo "To start the application:"
echo ""
echo "1. Start the backend (in one terminal):"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   python -m app.main"
echo ""
echo "2. Start the frontend (in another terminal):"
echo "   cd frontend"
echo "   npm start"
echo ""
echo "3. Open your browser to http://localhost:3000"
echo ""
echo "📚 For more information, see README.md"
