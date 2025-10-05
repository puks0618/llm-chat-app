# Quick Start Guide

## Prerequisites
- Python 3.8+
- Node.js 16+
- MySQL 8.0+
- Ollama

## Option 1: Automated Setup (Recommended)

```bash
# Run the setup script
./setup.sh

# Start all services
./start.sh
```

## Option 2: Manual Setup

### Backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your MySQL credentials
python -m app.main
```

### Frontend

```bash
cd frontend
npm install
npm start
```

### Ollama

```bash
ollama serve  # In one terminal
ollama pull llama3.1  # In another terminal
```

## Test the API

```bash
# Health check
curl http://localhost:8000/health

# Start a conversation
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "message": "Hello!", "title": "Test"}'
```

## Access Points

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Troubleshooting

See README.md for detailed troubleshooting steps.
