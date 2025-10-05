# 📊 View Database Tables and Rows

## Current Setup: SQLite Database

Your app is using SQLite database: `llm_chat.db`

---

## 🚀 **Method 1: Python Script (Easiest)**

### Step 1: Create Test Data First

```bash
cd /Users/spartan/Desktop/HW5-Agentic

# Use curl to create conversations
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "message": "What is FastAPI?", "title": "FastAPI Tutorial"}'

curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "message": "Explain React hooks", "title": "React Learning"}'
```

### Step 2: View Tables with Python

```bash
cd /Users/spartan/Desktop/HW5-Agentic

python3 << 'EOF'
import sqlite3
from tabulate import tabulate

# Connect to database
conn = sqlite3.connect('backend/llm_chat.db')
cursor = conn.cursor()

print("=" * 100)
print("CONVERSATIONS TABLE")
print("=" * 100)

# Get conversations
cursor.execute("SELECT * FROM conversations")
conversations = cursor.fetchall()
headers = ["ID", "User ID", "Title", "Created At", "Updated At"]
print(tabulate(conversations, headers=headers, tablefmt="grid"))

print("\n" + "=" * 100)
print("MESSAGES TABLE")
print("=" * 100)

# Get messages
cursor.execute("SELECT id, conversation_id, role, substr(content, 1, 50) as content, created_at FROM messages")
messages = cursor.fetchall()
headers = ["ID", "Conv ID", "Role", "Content (truncated)", "Created At"]
print(tabulate(messages, headers=headers, tablefmt="grid"))

conn.close()
EOF
```

---

## 🔧 **Method 2: SQLite Command Line**

```bash
cd /Users/spartan/Desktop/HW5-Agentic/backend

# Open SQLite
sqlite3 llm_chat.db

# Then run these SQL commands:
```

### View Table Structures:
```sql
-- See conversations table structure
.schema conversations

-- See messages table structure
.schema messages
```

### View Data:
```sql
-- Configure display
.mode column
.headers on
.width 5 8 30 20 20

-- View all conversations
SELECT * FROM conversations;

-- View all messages (with truncated content)
SELECT 
    id, 
    conversation_id, 
    role, 
    substr(content, 1, 50) as content,
    created_at 
FROM messages;

-- Exit SQLite
.quit
```

---

## 📸 **Method 3: For Screenshots (Best Quality)**

### Option A: Using DB Browser for SQLite (GUI)

1. **Install DB Browser:**
   ```bash
   brew install --cask db-browser-for-sqlite
   ```

2. **Open the database:**
   - Launch "DB Browser for SQLite"
   - Click "Open Database"
   - Navigate to: `/Users/spartan/Desktop/HW5-Agentic/backend/llm_chat.db`

3. **View Tables:**
   - Click "Browse Data" tab
   - Select "conversations" from dropdown
   - **📸 Screenshot this!**
   - Select "messages" from dropdown
   - **📸 Screenshot this!**

---

### Option B: Terminal with Pretty Output

```bash
cd /Users/spartan/Desktop/HW5-Agentic/backend

# Install tabulate if needed
pip3 install tabulate

# View tables
sqlite3 llm_chat.db << 'EOF'
.mode column
.headers on
.width 5 10 30 25 25
SELECT * FROM conversations;
.width 5 10 12 50 25
SELECT id, conversation_id, role, substr(content,1,50) as content, created_at FROM messages;
EOF
```

---

## 🎯 **Method 4: Automated View Script**

I'll create a script for you:

```bash
cd /Users/spartan/Desktop/HW5-Agentic

python3 << 'EOF'
import sqlite3
import os

db_path = 'backend/llm_chat.db'

if not os.path.exists(db_path):
    print(f"❌ Database not found at {db_path}")
    print("Make sure the backend has run at least once to create the database.")
    exit(1)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("\n" + "=" * 100)
print("📊 CONVERSATIONS TABLE")
print("=" * 100 + "\n")

cursor.execute("SELECT * FROM conversations")
conversations = cursor.fetchall()

if conversations:
    print(f"{'ID':<5} {'User ID':<10} {'Title':<40} {'Created At':<25} {'Updated At':<25}")
    print("-" * 100)
    for row in conversations:
        conv_id, user_id, title, created_at, updated_at = row
        print(f"{conv_id:<5} {user_id:<10} {title:<40} {created_at:<25} {updated_at:<25}")
    print(f"\n✅ Total: {len(conversations)} conversation(s)")
else:
    print("⚠️  No conversations found. Create some using the API first.")

print("\n" + "=" * 100)
print("💬 MESSAGES TABLE")
print("=" * 100 + "\n")

cursor.execute("SELECT * FROM messages")
messages = cursor.fetchall()

if messages:
    print(f"{'ID':<5} {'Conv ID':<10} {'Role':<12} {'Content':<60} {'Created At':<25}")
    print("-" * 100)
    for row in messages:
        msg_id, conv_id, role, content, created_at = row
        # Truncate content for display
        content_display = content[:57] + "..." if len(content) > 60 else content
        print(f"{msg_id:<5} {conv_id:<10} {role:<12} {content_display:<60} {created_at:<25}")
    print(f"\n✅ Total: {len(messages)} message(s)")
else:
    print("⚠️  No messages found. Create some using the API first.")

print("\n" + "=" * 100)

# Get some statistics
cursor.execute("SELECT COUNT(*) FROM conversations")
conv_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM messages")
msg_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(DISTINCT user_id) FROM conversations")
user_count = cursor.fetchone()[0]

print(f"📈 Statistics:")
print(f"   - Total Conversations: {conv_count}")
print(f"   - Total Messages: {msg_count}")
print(f"   - Unique Users: {user_count}")
print("=" * 100 + "\n")

conn.close()
EOF
```

**📸 Screenshot the output!**

---

## 📋 **SQL Queries for Screenshots**

Use these queries to show different views:

### Query 1: All Conversations
```sql
SELECT 
    id,
    user_id,
    title,
    created_at,
    updated_at
FROM conversations
ORDER BY created_at DESC;
```

### Query 2: All Messages with Full Details
```sql
SELECT 
    m.id,
    m.conversation_id,
    c.title as conversation_title,
    m.role,
    m.content,
    m.created_at
FROM messages m
JOIN conversations c ON m.conversation_id = c.id
ORDER BY m.conversation_id, m.created_at;
```

### Query 3: Message Count per Conversation
```sql
SELECT 
    c.id,
    c.title,
    COUNT(m.id) as message_count
FROM conversations c
LEFT JOIN messages m ON c.id = m.conversation_id
GROUP BY c.id, c.title;
```

---

## ✅ **Quick Checklist for Database Screenshots**

You need **2 main screenshots**:

- [ ] **Screenshot 1:** Conversations table with all columns and rows
- [ ] **Screenshot 2:** Messages table with all columns and rows

**Optional bonus screenshots:**
- [ ] Table structure (schemas)
- [ ] SQL query results
- [ ] Statistics/counts

---

## 🎯 **Recommended Approach for Screenshots**

1. **Generate test data** (use Postman or curl)
2. **Use Python script** (Method 4) - clean, formatted output
3. **Screenshot the terminal** output
4. **Alternative:** Use DB Browser for SQLite for GUI screenshots

---

## 🚨 **If Database is Empty**

Run these commands to create test data:

```bash
# Make sure backend is running first!

# Create conversation 1
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "message": "What is FastAPI?", "title": "FastAPI Tutorial"}'

# Create conversation 2  
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "message": "Explain React hooks", "title": "React Learning"}'

# Continue conversation 1
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "message": "Show me an example", "conversation_id": 1}'
```

Then view the database using any method above!

---

**Ready to view your tables! Choose the method you prefer and take those screenshots! 📸**
