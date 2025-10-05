# Testing Script for LLM Chat API

## Quick Test Sequence

Run these commands in order to test the complete workflow:

### 1. Health Check
curl -X GET http://localhost:8000/health

### 2. Start First Conversation
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "message": "Hello! Can you help me learn about Python?",
    "title": "Python Learning"
  }'

# Note the conversation_id from the response

### 3. Continue the Conversation
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "message": "What are Python decorators?",
    "conversation_id": 1
  }'

### 4. Start Second Conversation
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "message": "Tell me about JavaScript",
    "title": "JavaScript Basics"
  }'

### 5. List All Conversations
curl -X GET "http://localhost:8000/ai/conversations?user_id=1"

### 6. Get Messages from First Conversation
curl -X GET http://localhost:8000/ai/messages/1

### 7. Get Messages from Second Conversation
curl -X GET http://localhost:8000/ai/messages/2

## Advanced Testing

### Test with Long Message
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "message": "Can you explain the differences between SQL and NoSQL databases, including their use cases, advantages, and disadvantages?",
    "title": "Database Discussion"
  }'

### Test Error Handling - Invalid Conversation ID
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "message": "This should fail",
    "conversation_id": 99999
  }'

### Test Error Handling - Missing Required Field
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1
  }'

### View API Documentation
# Open in browser:
# http://localhost:8000/docs

## Python Testing Script

Create a file `test_api.py`:

```python
import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    response = requests.get(f"{BASE_URL}/health")
    print("Health Check:", response.json())
    return response.status_code == 200

def test_new_conversation():
    data = {
        "user_id": 1,
        "message": "Hello, AI!",
        "title": "Test Chat"
    }
    response = requests.post(f"{BASE_URL}/ai/chat", json=data)
    print("New Conversation:", response.json())
    return response.json()

def test_continue_conversation(conv_id):
    data = {
        "user_id": 1,
        "message": "Tell me more",
        "conversation_id": conv_id
    }
    response = requests.post(f"{BASE_URL}/ai/chat", json=data)
    print("Continue Conversation:", response.json())
    return response.json()

def test_get_conversations():
    response = requests.get(f"{BASE_URL}/ai/conversations", params={"user_id": 1})
    print("Conversations:", response.json())
    return response.json()

def test_get_messages(conv_id):
    response = requests.get(f"{BASE_URL}/ai/messages/{conv_id}")
    print("Messages:", json.dumps(response.json(), indent=2))
    return response.json()

if __name__ == "__main__":
    # Run tests
    print("\\n=== Testing API ===\\n")
    
    if test_health():
        print("✓ Health check passed\\n")
    
    # Start new conversation
    result = test_new_conversation()
    conv_id = result["conversation_id"]
    print(f"✓ Created conversation {conv_id}\\n")
    
    # Continue conversation
    test_continue_conversation(conv_id)
    print(f"✓ Continued conversation {conv_id}\\n")
    
    # List conversations
    test_get_conversations()
    print("✓ Listed conversations\\n")
    
    # Get messages
    test_get_messages(conv_id)
    print("✓ Retrieved messages\\n")
    
    print("=== All tests completed ===")
```

Run with: `python test_api.py`
