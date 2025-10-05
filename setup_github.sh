#!/bin/bash
# Quick GitHub Repository Setup Script

echo "🚀 GitHub Repository Setup for LLM Chat App"
echo "============================================="
echo ""

# Step 1: Configure Git Identity
echo "📝 Step 1: Configure Git Identity"
echo ""
read -p "Enter your GitHub email: " GIT_EMAIL
read -p "Enter your GitHub username: " GIT_USERNAME

git config --global user.email "$GIT_EMAIL"
git config --global user.name "$GIT_USERNAME"

echo "✅ Git identity configured!"
echo ""

# Step 2: Check if already initialized
if [ -d .git ]; then
    echo "✅ Git repository already initialized"
else
    echo "📦 Initializing git repository..."
    git init
    git branch -M main
fi

# Step 3: Create initial commit
echo ""
echo "📦 Step 2: Creating initial commit..."
git add .
git commit -m "Initial commit: LLM Chat Application with FastAPI, React, and Ollama

- Backend: FastAPI with SQLAlchemy, Pydantic schemas, and Ollama integration
- Frontend: React with Redux Toolkit for state management
- Database: MySQL support with conversation and message models
- Features: Multi-user chat, conversation history, AI responses via Ollama
- Documentation: Comprehensive guides for setup, testing, and deployment"

echo "✅ Initial commit created!"
echo ""

# Step 4: Instructions for GitHub
echo "============================================="
echo "🌐 Step 3: Create Repository on GitHub"
echo "============================================="
echo ""
echo "1. Go to: https://github.com/new"
echo "2. Repository name: llm-chat-app (or your choice)"
echo "3. Description: Full-stack LLM Chat with FastAPI, React & Ollama"
echo "4. Visibility: Public or Private"
echo "5. DO NOT initialize with README"
echo "6. Click 'Create repository'"
echo ""
echo "============================================="
echo "🔗 Step 4: Connect to GitHub"
echo "============================================="
echo ""
read -p "Enter your GitHub repository name (e.g., llm-chat-app): " REPO_NAME
echo ""
echo "Run these commands:"
echo ""
echo "  git remote add origin https://github.com/$GIT_USERNAME/$REPO_NAME.git"
echo "  git push -u origin main"
echo ""
echo "============================================="
echo "💡 Copy and run the commands above!"
echo "============================================="
