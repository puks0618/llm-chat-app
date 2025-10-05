# Submission Screenshot Guide

## Required Screenshots for Submission

### 1. API Responses in Swagger/Postman

#### A. Access Swagger UI
Open in your browser:
```
http://localhost:8000/docs
```

**Screenshots to take:**

1. **Swagger UI Overview**
   - Take a screenshot showing all endpoints: `/ai/chat`, `/ai/conversations`, `/ai/messages/{conversation_id}`

2. **POST /ai/chat - Start New Conversation**
   - Click on `POST /ai/chat`
   - Click "Try it out"
   - Use this request body:
   ```json
   {
     "user_id": 1,
     "message": "What is FastAPI?",
     "title": "Learning FastAPI"
   }
   ```
   - Click "Execute"
   - **Screenshot the Response** showing:
     - Status code: 200
     - Response body with `conversation_id` and `reply`

3. **POST /ai/chat - Continue Conversation**
   - Use the same endpoint
   - Request body (use conversation_id from previous response):
   ```json
   {
     "user_id": 1,
     "message": "Can you give me an example?",
     "conversation_id": 1
   }
   ```
   - **Screenshot the Response**

4. **GET /ai/conversations**
   - Click on `GET /ai/conversations`
   - Click "Try it out"
   - Enter `user_id`: `1`
   - Click "Execute"
   - **Screenshot the Response** showing list of conversations

5. **GET /ai/messages/{conversation_id}**
   - Click on `GET /ai/messages/{conversation_id}`
   - Click "Try it out"
   - Enter `conversation_id`: `1`
   - Click "Execute"
   - **Screenshot the Response** showing all messages in the conversation

---

### 2. Database Tables with Rows

Since we're using SQLite, here's how to view the data:

#### Option A: Using Command Line
```bash
# Navigate to backend directory
cd /Users/spartan/Desktop/HW5-Agentic/backend

# Open SQLite database
sqlite3 llm_chat.db

# Run these SQL commands and screenshot each result:

-- View conversations table structure
.schema conversations

-- View all conversations
SELECT * FROM conversations;

-- View messages table structure
.schema messages

-- View all messages
SELECT * FROM messages;

-- Exit
.quit
```

#### Option B: Using DB Browser for SQLite
1. Download DB Browser for SQLite: https://sqlitebrowser.org/
2. Open the database file: `/Users/spartan/Desktop/HW5-Agentic/backend/llm_chat.db`
3. Go to "Browse Data" tab
4. **Screenshot:**
   - Conversations table with data
   - Messages table with data

#### Option C: Using Python Script to View Data
```bash
cd /Users/spartan/Desktop/HW5-Agentic
python3 << 'EOF'
import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect('backend/llm_chat.db')

# View conversations
print("=" * 80)
print("CONVERSATIONS TABLE")
print("=" * 80)
conversations = pd.read_sql_query("SELECT * FROM conversations", conn)
print(conversations.to_string())

print("\n" + "=" * 80)
print("MESSAGES TABLE")
print("=" * 80)
messages = pd.read_sql_query("SELECT * FROM messages", conn)
print(messages.to_string())

conn.close()
EOF
```

**Take screenshots of the terminal output showing both tables with data.**

---

### 3. Code Screenshots

#### A. Backend Code
Take screenshots of these key files:

1. **models.py** (Database Models)
   - `/Users/spartan/Desktop/HW5-Agentic/backend/app/models.py`
   - Show Conversation and Message models

2. **schemas.py** (Pydantic Schemas)
   - `/Users/spartan/Desktop/HW5-Agentic/backend/app/schemas.py`
   - Show ChatIn, ChatOut, and other schemas

3. **ai.py** (Router/Endpoints)
   - `/Users/spartan/Desktop/HW5-Agentic/backend/app/routers/ai.py`
   - Show the three main endpoints and call_ollama function

4. **main.py** (FastAPI App)
   - `/Users/spartan/Desktop/HW5-Agentic/backend/app/main.py`
   - Show app initialization and router inclusion

#### B. Frontend Code
Take screenshots of these key files:

1. **chatSlice.js** (Redux Slice)
   - `/Users/spartan/Desktop/HW5-Agentic/frontend/src/store/chatSlice.js`
   - Show thunks: fetchConversations, fetchMessages, sendMessage

2. **App.js** (Main Component)
   - `/Users/spartan/Desktop/HW5-Agentic/frontend/src/App.js`
   - Show the main app structure

3. **Component Files**
   - `ConversationList.js`
   - `MessageList.js`
   - `MessageInput.js`

---

### 4. Working Chat UI Screenshots

#### Step-by-Step UI Screenshots:

1. **Empty State**
   - Open `http://localhost:3000`
   - **Screenshot:** Initial empty chat screen with "Start a conversation" message

2. **Sending First Message**
   - Type a message: "Hello! Tell me about React."
   - **Screenshot:** Message typed in input box before sending

3. **First Response**
   - After sending
   - **Screenshot:** User message and AI assistant response displayed

4. **Conversation in Sidebar**
   - **Screenshot:** Sidebar showing the new conversation

5. **Continuing Conversation**
   - Send another message: "What are React hooks?"
   - **Screenshot:** Multiple messages in the conversation

6. **Multiple Conversations**
   - Click "New Chat"
   - Start a new conversation
   - **Screenshot:** Sidebar showing multiple conversations

7. **Loading State**
   - Send a message
   - **Screenshot:** Capture the "typing indicator" while waiting for response

8. **Full Application View**
   - **Screenshot:** Full application showing:
     - Sidebar with multiple conversations
     - Active chat with multiple messages
     - Input box at bottom

---

## Quick Test Data Generation Script

Run this to create test data for screenshots:

```bash
# Test 1: Create first conversation
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "message": "What is FastAPI?", "title": "FastAPI Tutorial"}'

# Test 2: Continue first conversation
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "message": "Can you show me a simple example?", "conversation_id": 1}'

# Test 3: Create second conversation
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "message": "Explain React hooks", "title": "React Learning"}'

# Test 4: Continue second conversation
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "message": "What is useState?", "conversation_id": 2}'

# Test 5: List all conversations
curl -X GET "http://localhost:8000/ai/conversations?user_id=1"

# Test 6: Get messages from conversation 1
curl -X GET "http://localhost:8000/ai/messages/1"
```

---

## Checklist for Submission

### ✅ API Screenshots
- [ ] Swagger UI overview
- [ ] POST /ai/chat - new conversation (request + response)
- [ ] POST /ai/chat - continue conversation (request + response)
- [ ] GET /ai/conversations (response with list)
- [ ] GET /ai/messages/{id} (response with messages)

### ✅ Database Screenshots
- [ ] Conversations table structure
- [ ] Conversations table with data rows
- [ ] Messages table structure
- [ ] Messages table with data rows

### ✅ Code Screenshots
- [ ] Backend: models.py
- [ ] Backend: schemas.py
- [ ] Backend: routers/ai.py
- [ ] Backend: main.py
- [ ] Frontend: chatSlice.js
- [ ] Frontend: App.js
- [ ] Frontend: Component files

### ✅ UI Screenshots
- [ ] Empty state
- [ ] First message sent
- [ ] AI response received
- [ ] Conversation in sidebar
- [ ] Multiple messages
- [ ] Multiple conversations
- [ ] Loading/typing indicator
- [ ] Full application view

---

## Tips for Good Screenshots

1. **Use full screen** or maximize windows
2. **Clear, high resolution** - no blurry images
3. **Show relevant parts** - don't crop important information
4. **Label screenshots** - add filename or description
5. **Dark mode or light mode** - be consistent
6. **Remove sensitive data** - if any

---

## Alternative: Screen Recording

Consider making a short video (1-2 minutes) showing:
1. Opening Swagger UI and testing endpoints
2. Viewing database tables
3. Using the chat UI
4. Creating multiple conversations

Tools: QuickTime (Mac), OBS Studio, or Loom
