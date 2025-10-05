# GitHub Repository Setup Guide

## Step 1: Initialize Git Repository (Locally)

```bash
cd /Users/spartan/Desktop/HW5-Agentic

# Initialize git
git init

# Add all files
git add .

# Make first commit
git commit -m "Initial commit: LLM Chat Application with FastAPI, React, and Ollama"
```

## Step 2: Create Repository on GitHub

1. Go to https://github.com/new
2. **Repository name:** `llm-chat-app` (or your preferred name)
3. **Description:** "Full-stack LLM Chat Application with FastAPI backend, React frontend, and Ollama integration"
4. **Visibility:** Choose Public or Private
5. **DO NOT** initialize with README (we already have one)
6. Click "Create repository"

## Step 3: Connect Local Repository to GitHub

After creating the repository on GitHub, you'll see a page with commands. Use these:

```bash
# Add remote origin (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/llm-chat-app.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

## Step 4: Verify Upload

Go to your repository URL: `https://github.com/YOUR_USERNAME/llm-chat-app`

You should see all your files uploaded!

## Optional: Add GitHub Topics

On your repository page, click the gear icon ⚙️ next to "About" and add topics:
- `fastapi`
- `react`
- `ollama`
- `llm`
- `chat-application`
- `python`
- `mysql`
- `redux`

## Future Updates

To push changes to GitHub:

```bash
# Stage changes
git add .

# Commit with message
git commit -m "Your commit message"

# Push to GitHub
git push
```

## Important Notes

✅ `.env` file is in `.gitignore` - your password won't be uploaded
✅ `node_modules/` and `venv/` are excluded - reduces repo size
✅ Database files are excluded - they're regenerated when you run the app
✅ `.env.example` is included - shows others what to configure

## Cloning Your Repo on Another Machine

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/llm-chat-app.git
cd llm-chat-app

# Set up backend
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp ../.env.example .env
# Edit .env with your settings
cd ..

# Set up frontend
cd frontend
npm install
cd ..

# Install and start Ollama
brew install ollama
ollama pull llama3.1

# Start services
# Terminal 1: Start Ollama
ollama serve

# Terminal 2: Start Backend
cd backend
source venv/bin/activate
python3 -m app.main

# Terminal 3: Start Frontend
cd frontend
npm start
```
