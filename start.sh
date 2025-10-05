#!/bin/bash

echo "🚀 Starting LLM Chat Application"
echo "================================"
echo ""

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Shutting down services..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    exit 0
}

trap cleanup SIGINT SIGTERM

# Check if Ollama is running
if ! pgrep -x "ollama" > /dev/null; then
    echo "Starting Ollama service..."
    nohup ollama serve > /dev/null 2>&1 &
    sleep 2
fi

echo "✓ Ollama is running"

# Start backend
echo "Starting backend server..."
cd backend
source venv/bin/activate
python -m app.main > ../backend.log 2>&1 &
BACKEND_PID=$!
cd ..
sleep 3

if ps -p $BACKEND_PID > /dev/null; then
    echo "✓ Backend server started (PID: $BACKEND_PID)"
    echo "  API: http://localhost:8000"
    echo "  Docs: http://localhost:8000/docs"
else
    echo "❌ Failed to start backend server"
    echo "Check backend.log for details"
    exit 1
fi

# Start frontend
echo "Starting frontend server..."
cd frontend
npm start > ../frontend.log 2>&1 &
FRONTEND_PID=$!
cd ..
sleep 5

if ps -p $FRONTEND_PID > /dev/null; then
    echo "✓ Frontend server started (PID: $FRONTEND_PID)"
    echo "  App: http://localhost:3000"
else
    echo "❌ Failed to start frontend server"
    echo "Check frontend.log for details"
    kill $BACKEND_PID
    exit 1
fi

echo ""
echo "✅ All services are running!"
echo ""
echo "Open http://localhost:3000 in your browser"
echo ""
echo "Press Ctrl+C to stop all services"
echo ""

# Wait for processes
wait $BACKEND_PID $FRONTEND_PID
