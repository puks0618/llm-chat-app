#!/usr/bin/env python3
"""
Script to populate MySQL database with test conversations
"""
import requests
import time
import json

API_URL = "http://localhost:8000/ai/chat"

def send_request(user_id, message, title=None, conversation_id=None):
    """Send a chat request to the API"""
    payload = {
        "user_id": user_id,
        "message": message
    }
    if title:
        payload["title"] = title
    if conversation_id:
        payload["conversation_id"] = conversation_id
    
    try:
        response = requests.post(API_URL, json=payload, timeout=60)
        response.raise_for_status()
        result = response.json()
        print(f"✅ Success: {title or 'Continue conversation'}")
        print(f"   Conversation ID: {result.get('conversation_id')}")
        print(f"   Reply: {result.get('reply', '')[:80]}...")
        print()
        return result
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")
        return None

def main():
    print("🚀 Populating MySQL Database with Test Data")
    print("=" * 50)
    print()
    
    # Check if API is running
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✅ Backend server is running\n")
        else:
            print("❌ Backend server not responding correctly")
            return
    except:
        print("❌ Backend server is not running!")
        print("   Start it with: cd backend && PYTHONPATH=$(pwd) ./venv/bin/python3 -m app.main")
        return
    
    # Conversation 1: About FastAPI
    print("📝 Creating Conversation 1: Learning FastAPI")
    result1 = send_request(1, "What is FastAPI?", "Learning FastAPI")
    if result1:
        conv1_id = result1["conversation_id"]
        time.sleep(2)
        send_request(1, "Can you show me an example?", conversation_id=conv1_id)
        time.sleep(2)
        send_request(1, "How does it compare to Flask?", conversation_id=conv1_id)
    
    time.sleep(2)
    
    # Conversation 2: About Python
    print("\n📝 Creating Conversation 2: Python Tips")
    result2 = send_request(1, "What are some Python best practices?", "Python Tips")
    if result2:
        conv2_id = result2["conversation_id"]
        time.sleep(2)
        send_request(1, "Tell me about list comprehensions", conversation_id=conv2_id)
    
    time.sleep(2)
    
    # Conversation 3: About Databases
    print("\n📝 Creating Conversation 3: Database Questions")
    result3 = send_request(2, "What is the difference between MySQL and SQLite?", "Database Questions")
    if result3:
        conv3_id = result3["conversation_id"]
        time.sleep(2)
        send_request(2, "When should I use each one?", conversation_id=conv3_id)
    
    print("\n" + "=" * 50)
    print("✅ Database population complete!")
    print("\nView the data with:")
    print("  ./view_mysql.sh")

if __name__ == "__main__":
    main()
