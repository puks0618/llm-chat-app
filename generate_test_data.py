#!/usr/bin/env python3
"""
Script to generate test data and view database contents for screenshots
"""

import requests
import json
import time
import sqlite3
from datetime import datetime

BASE_URL = "http://localhost:8000"

def print_separator(title):
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80 + "\n")

def create_test_conversations():
    """Create test conversations with the API"""
    print_separator("GENERATING TEST DATA")
    
    # Conversation 1: FastAPI
    print("Creating conversation 1: FastAPI Tutorial...")
    response1 = requests.post(f"{BASE_URL}/ai/chat", json={
        "user_id": 1,
        "message": "What is FastAPI and why should I use it?",
        "title": "FastAPI Tutorial"
    })
    print(f"✓ Created conversation 1")
    print(f"Response: {json.dumps(response1.json(), indent=2)}\n")
    time.sleep(2)
    
    # Continue conversation 1
    print("Continuing conversation 1...")
    response2 = requests.post(f"{BASE_URL}/ai/chat", json={
        "user_id": 1,
        "message": "Can you show me a simple FastAPI example?",
        "conversation_id": 1
    })
    print(f"✓ Continued conversation 1\n")
    time.sleep(2)
    
    # Conversation 2: React
    print("Creating conversation 2: React Learning...")
    response3 = requests.post(f"{BASE_URL}/ai/chat", json={
        "user_id": 1,
        "message": "Explain React hooks to me",
        "title": "React Learning"
    })
    print(f"✓ Created conversation 2")
    print(f"Response: {json.dumps(response3.json(), indent=2)}\n")
    time.sleep(2)
    
    # Continue conversation 2
    print("Continuing conversation 2...")
    response4 = requests.post(f"{BASE_URL}/ai/chat", json={
        "user_id": 1,
        "message": "What is the difference between useState and useEffect?",
        "conversation_id": 2
    })
    print(f"✓ Continued conversation 2\n")
    time.sleep(2)
    
    # Conversation 3: Python
    print("Creating conversation 3: Python Basics...")
    response5 = requests.post(f"{BASE_URL}/ai/chat", json={
        "user_id": 1,
        "message": "What are Python decorators?",
        "title": "Python Basics"
    })
    print(f"✓ Created conversation 3\n")
    
    print_separator("TEST DATA GENERATED SUCCESSFULLY")

def view_database():
    """View database contents"""
    print_separator("DATABASE CONTENTS")
    
    try:
        conn = sqlite3.connect('backend/llm_chat.db')
        cursor = conn.cursor()
        
        # View conversations
        print("CONVERSATIONS TABLE:")
        print("-" * 80)
        cursor.execute("SELECT * FROM conversations")
        conversations = cursor.fetchall()
        
        if conversations:
            print(f"{'ID':<5} {'User ID':<10} {'Title':<30} {'Created At':<20}")
            print("-" * 80)
            for conv in conversations:
                conv_id, user_id, title, created_at, updated_at = conv
                print(f"{conv_id:<5} {user_id:<10} {title:<30} {created_at:<20}")
        else:
            print("No conversations found.")
        
        print("\n")
        
        # View messages
        print("MESSAGES TABLE:")
        print("-" * 80)
        cursor.execute("SELECT * FROM messages")
        messages = cursor.fetchall()
        
        if messages:
            print(f"{'ID':<5} {'Conv ID':<10} {'Role':<12} {'Content':<50} {'Created At':<20}")
            print("-" * 80)
            for msg in messages:
                msg_id, conv_id, role, content, created_at = msg
                content_short = content[:47] + "..." if len(content) > 50 else content
                print(f"{msg_id:<5} {conv_id:<10} {role:<12} {content_short:<50} {created_at:<20}")
        else:
            print("No messages found.")
        
        conn.close()
        
        print("\n")
        print_separator("DATABASE VIEW COMPLETE")
        
    except Exception as e:
        print(f"Error viewing database: {e}")

def test_api_endpoints():
    """Test all API endpoints"""
    print_separator("TESTING API ENDPOINTS")
    
    # Test 1: Get conversations
    print("1. GET /ai/conversations")
    response = requests.get(f"{BASE_URL}/ai/conversations", params={"user_id": 1})
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")
    
    # Test 2: Get messages from conversation 1
    print("2. GET /ai/messages/1")
    response = requests.get(f"{BASE_URL}/ai/messages/1")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")
    
    # Test 3: Health check
    print("3. GET /health")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")
    
    print_separator("API TESTS COMPLETE")

def main():
    print("\n" + "🚀" * 40)
    print("  LLM CHAT - TEST DATA GENERATOR & DATABASE VIEWER")
    print("🚀" * 40)
    
    print("\nWhat would you like to do?")
    print("1. Generate test data (create conversations)")
    print("2. View database contents")
    print("3. Test API endpoints")
    print("4. Do all of the above")
    print("5. Exit")
    
    choice = input("\nEnter your choice (1-5): ").strip()
    
    if choice == "1":
        create_test_conversations()
    elif choice == "2":
        view_database()
    elif choice == "3":
        test_api_endpoints()
    elif choice == "4":
        create_test_conversations()
        time.sleep(1)
        view_database()
        time.sleep(1)
        test_api_endpoints()
    elif choice == "5":
        print("Goodbye!")
        return
    else:
        print("Invalid choice!")
        return
    
    print("\n✅ Complete! You can now take screenshots for your submission.")
    print("\nNext steps:")
    print("1. Open http://localhost:8000/docs for Swagger UI screenshots")
    print("2. Open http://localhost:3000 for frontend UI screenshots")
    print("3. Take screenshots of the output above for database contents")
    print("4. See SCREENSHOT_GUIDE.md for detailed instructions")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
