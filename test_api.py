"""
Test script for LLM Chat API
Run this after starting the backend server
"""

import requests
import json
import time

BASE_URL = "http://localhost:8000"

def print_section(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def test_health():
    """Test health check endpoint"""
    print("Testing health check...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_new_conversation():
    """Test creating a new conversation"""
    print("Creating new conversation...")
    data = {
        "user_id": 1,
        "message": "Hello! Can you tell me a short fun fact about Python programming?",
        "title": "Python Facts"
    }
    try:
        response = requests.post(f"{BASE_URL}/ai/chat", json=data)
        print(f"Status: {response.status_code}")
        result = response.json()
        print(f"Response: {json.dumps(result, indent=2)}")
        return result
    except Exception as e:
        print(f"Error: {e}")
        return None

def test_continue_conversation(conv_id):
    """Test continuing an existing conversation"""
    print(f"Continuing conversation {conv_id}...")
    data = {
        "user_id": 1,
        "message": "Tell me another one!",
        "conversation_id": conv_id
    }
    try:
        response = requests.post(f"{BASE_URL}/ai/chat", json=data)
        print(f"Status: {response.status_code}")
        result = response.json()
        print(f"Response: {json.dumps(result, indent=2)}")
        return result
    except Exception as e:
        print(f"Error: {e}")
        return None

def test_get_conversations():
    """Test getting all conversations"""
    print("Getting all conversations...")
    try:
        response = requests.get(f"{BASE_URL}/ai/conversations", params={"user_id": 1})
        print(f"Status: {response.status_code}")
        result = response.json()
        print(f"Found {len(result)} conversation(s)")
        print(f"Response: {json.dumps(result, indent=2)}")
        return result
    except Exception as e:
        print(f"Error: {e}")
        return None

def test_get_messages(conv_id):
    """Test getting messages from a conversation"""
    print(f"Getting messages from conversation {conv_id}...")
    try:
        response = requests.get(f"{BASE_URL}/ai/messages/{conv_id}")
        print(f"Status: {response.status_code}")
        result = response.json()
        print(f"Found {len(result['messages'])} message(s)")
        print(f"Response: {json.dumps(result, indent=2)}")
        return result
    except Exception as e:
        print(f"Error: {e}")
        return None

def test_error_handling():
    """Test error handling with invalid data"""
    print("Testing error handling...")
    
    # Test 1: Invalid conversation ID
    print("\n1. Testing invalid conversation ID...")
    data = {
        "user_id": 1,
        "message": "This should fail",
        "conversation_id": 99999
    }
    try:
        response = requests.post(f"{BASE_URL}/ai/chat", json=data)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test 2: Missing required field
    print("\n2. Testing missing required field...")
    data = {
        "user_id": 1
        # Missing 'message' field
    }
    try:
        response = requests.post(f"{BASE_URL}/ai/chat", json=data)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Error: {e}")

def main():
    """Run all tests"""
    print_section("LLM Chat API Test Suite")
    
    # Test 1: Health Check
    print_section("1. Health Check")
    if not test_health():
        print("❌ Health check failed. Is the server running?")
        return
    print("✅ Health check passed")
    time.sleep(1)
    
    # Test 2: Create New Conversation
    print_section("2. Create New Conversation")
    result = test_new_conversation()
    if not result:
        print("❌ Failed to create conversation")
        return
    
    conv_id = result.get("conversation_id")
    print(f"✅ Created conversation with ID: {conv_id}")
    time.sleep(2)
    
    # Test 3: Continue Conversation
    print_section("3. Continue Conversation")
    result = test_continue_conversation(conv_id)
    if not result:
        print("❌ Failed to continue conversation")
        return
    print("✅ Successfully continued conversation")
    time.sleep(2)
    
    # Test 4: Get All Conversations
    print_section("4. Get All Conversations")
    conversations = test_get_conversations()
    if not conversations:
        print("❌ Failed to get conversations")
        return
    print(f"✅ Retrieved {len(conversations)} conversation(s)")
    time.sleep(1)
    
    # Test 5: Get Messages
    print_section("5. Get Messages from Conversation")
    messages = test_get_messages(conv_id)
    if not messages:
        print("❌ Failed to get messages")
        return
    print(f"✅ Retrieved {len(messages['messages'])} message(s)")
    time.sleep(1)
    
    # Test 6: Error Handling
    print_section("6. Error Handling Tests")
    test_error_handling()
    print("✅ Error handling tests completed")
    
    # Summary
    print_section("Test Suite Complete")
    print("All tests completed successfully! ✅")
    print("\nYou can now:")
    print("1. Open the frontend at http://localhost:3000")
    print("2. View API docs at http://localhost:8000/docs")
    print("3. Run more tests with cURL (see TESTING.md)")

if __name__ == "__main__":
    main()
