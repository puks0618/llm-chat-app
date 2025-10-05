#!/bin/bash
# Script to populate MySQL database with test conversations

echo "🚀 Populating MySQL Database with Test Data"
echo "=================================================="
echo ""

# Check if server is running
if ! lsof -i :8000 | grep -q LISTEN; then
    echo "❌ Backend server is not running on port 8000!"
    echo "   Start it first with: cd backend && python3 -m app.main"
    exit 1
fi

echo "✅ Backend server is running"
echo ""

# Conversation 1: About FastAPI
echo "📝 Creating Conversation 1: Learning FastAPI"
echo "   Request: What is FastAPI?"
CONV1=$(curl -s -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "message": "What is FastAPI?", "title": "Learning FastAPI"}')
CONV1_ID=$(echo $CONV1 | python3 -c "import sys, json; print(json.load(sys.stdin)['conversation_id'])" 2>/dev/null || echo "1")
echo "   ✅ Created conversation ID: $CONV1_ID"
sleep 2

echo "   Request: Can you show me an example?"
curl -s -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d "{\"user_id\": 1, \"message\": \"Can you show me an example?\", \"conversation_id\": $CONV1_ID}" > /dev/null
echo "   ✅ Added message to conversation $CONV1_ID"
sleep 2

echo "   Request: How does it compare to Flask?"
curl -s -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d "{\"user_id\": 1, \"message\": \"How does it compare to Flask?\", \"conversation_id\": $CONV1_ID}" > /dev/null
echo "   ✅ Added message to conversation $CONV1_ID"
sleep 2

echo ""
echo "📝 Creating Conversation 2: Python Tips"
echo "   Request: What are some Python best practices?"
CONV2=$(curl -s -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "message": "What are some Python best practices?", "title": "Python Tips"}')
CONV2_ID=$(echo $CONV2 | python3 -c "import sys, json; print(json.load(sys.stdin)['conversation_id'])" 2>/dev/null || echo "2")
echo "   ✅ Created conversation ID: $CONV2_ID"
sleep 2

echo "   Request: Tell me about list comprehensions"
curl -s -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d "{\"user_id\": 1, \"message\": \"Tell me about list comprehensions\", \"conversation_id\": $CONV2_ID}" > /dev/null
echo "   ✅ Added message to conversation $CONV2_ID"
sleep 2

echo ""
echo "📝 Creating Conversation 3: Database Questions"
echo "   Request: What is the difference between MySQL and SQLite?"
CONV3=$(curl -s -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": 2, "message": "What is the difference between MySQL and SQLite?", "title": "Database Questions"}')
CONV3_ID=$(echo $CONV3 | python3 -c "import sys, json; print(json.load(sys.stdin)['conversation_id'])" 2>/dev/null || echo "3")
echo "   ✅ Created conversation ID: $CONV3_ID"
sleep 2

echo "   Request: When should I use each one?"
curl -s -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d "{\"user_id\": 2, \"message\": \"When should I use each one?\", \"conversation_id\": $CONV3_ID}" > /dev/null
echo "   ✅ Added message to conversation $CONV3_ID"

echo ""
echo "=================================================="
echo "✅ Database population complete!"
echo ""
echo "View the data with:"
echo "  ./view_mysql.sh"
