# 📸 Quick Screenshot Reference for Submission

## 🎯 What You Need

### 1. API Responses (Swagger/Postman)
**URL:** `http://localhost:8000/docs`

**5 Screenshots needed:**
1. Swagger UI overview showing all endpoints
2. POST /ai/chat - New conversation (request + 200 response)
3. POST /ai/chat - Continue conversation (request + 200 response)  
4. GET /ai/conversations - List of conversations
5. GET /ai/messages/1 - Messages from a conversation

---

### 2. Database Tables with Rows
**Options:**

**Option A - Command Line (Easiest):**
```bash
cd /Users/spartan/Desktop/HW5-Agentic
python3 generate_test_data.py
# Choose option 2 to view database
```

**Option B - SQLite directly:**
```bash
cd /Users/spartan/Desktop/HW5-Agentic/backend
sqlite3 llm_chat.db
.mode column
.headers on
SELECT * FROM conversations;
SELECT * FROM messages;
.quit
```

**2 Screenshots needed:**
1. Conversations table with data
2. Messages table with data

---

### 3. Code Screenshots

**Backend Code (4 files):**
- `backend/app/models.py` - Conversation & Message models
- `backend/app/schemas.py` - Pydantic schemas  
- `backend/app/routers/ai.py` - API endpoints
- `backend/app/main.py` - FastAPI app

**Frontend Code (4 files):**
- `frontend/src/store/chatSlice.js` - Redux slice with thunks
- `frontend/src/App.js` - Main app component
- `frontend/src/components/MessageList.js`
- `frontend/src/components/ConversationList.js`

---

### 4. Working Chat UI

**URL:** `http://localhost:3000`

**6-8 Screenshots needed:**
1. Empty state (initial screen)
2. First message sent + AI response
3. Sidebar showing conversation
4. Multiple messages in a conversation
5. Creating a new chat
6. Multiple conversations in sidebar
7. Full app view (sidebar + messages + input)
8. (Bonus) Typing indicator while waiting

---

## 🚀 Quick Start to Generate Everything

### Step 1: Generate Test Data
```bash
cd /Users/spartan/Desktop/HW5-Agentic
python3 generate_test_data.py
# Choose option 4 (Do all)
```

### Step 2: Take Swagger Screenshots
1. Open: `http://localhost:8000/docs`
2. Test each endpoint
3. Screenshot each request/response

### Step 3: Take Database Screenshots
- Run the script again, choose option 2
- Screenshot the terminal output

### Step 4: Take UI Screenshots  
1. Open: `http://localhost:3000`
2. Interact with the chat
3. Screenshot different states

### Step 5: Take Code Screenshots
- Open files in VS Code
- Screenshot key sections

---

## 📝 Sample Test Messages for UI

```
Message 1: "What is FastAPI?"
Message 2: "Can you explain React hooks?"
Message 3: "Tell me about Python decorators"
Message 4: "What's the difference between SQL and NoSQL?"
Message 5: "Explain async/await in JavaScript"
```

---

## ✅ Final Checklist

- [ ] 5 Swagger/API screenshots
- [ ] 2 Database table screenshots
- [ ] 8 Code file screenshots (4 backend + 4 frontend)
- [ ] 6-8 UI screenshots
- [ ] **Total: ~20-25 screenshots**

---

## 💡 Pro Tips

1. **High Quality:** Use full screen, high resolution
2. **Annotate:** Add arrows or highlights if needed
3. **Organize:** Name files clearly (e.g., `1_swagger_overview.png`)
4. **Consistency:** Use same theme throughout (dark/light)
5. **Working Data:** Make sure screenshots show actual data, not empty states

---

## 🎬 Alternative: Screen Recording

Record a 2-3 minute video showing:
1. Testing APIs in Swagger (30 sec)
2. Viewing database (30 sec)  
3. Using chat UI (60 sec)
4. Quick code walkthrough (30 sec)

Tools: QuickTime, OBS Studio, Loom

---

**Ready to go! Run the commands above and start capturing your screenshots! 📸**
