# 📊 View MySQL Database Tables and Rows

## Step-by-Step Guide to View MySQL Data

### **Step 1: Check if MySQL Database Exists**

```bash
mysql -u root -p -e "SHOW DATABASES;"
```

Enter your MySQL password when prompted. Look for `llm_chat` database in the list.

If it doesn't exist, create it:
```bash
mysql -u root -p -e "CREATE DATABASE llm_chat CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

---

### **Step 2: Update Backend to Use MySQL**

Edit your `.env` file:
```bash
nano /Users/spartan/Desktop/HW5-Agentic/backend/.env
```

Change from SQLite to MySQL:
```env
# Database Configuration
# Comment out SQLite:
# DATABASE_URL=sqlite:///./llm_chat.db

# Uncomment and update MySQL (replace YOUR_PASSWORD):
DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/llm_chat

# Ollama Configuration
OLLAMA_API_URL=http://localhost:11434/api/generate
OLLAMA_MODEL=llama3.1
```

---

### **Step 3: Restart Backend Server**

```bash
cd /Users/spartan/Desktop/HW5-Agentic/backend
PYTHONPATH=/Users/spartan/Desktop/HW5-Agentic/backend ./venv/bin/python -m app.main
```

The tables will be created automatically when the server starts!

---

### **Step 4: Create Test Data**

Use Postman or curl to create conversations:

```bash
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

---

### **Step 5: View MySQL Tables**

#### **Method 1: MySQL Command Line** ⭐

```bash
# Login to MySQL
mysql -u root -p

# Use the database
USE llm_chat;

# View conversations table
SELECT * FROM conversations;

# View messages table
SELECT * FROM messages;

# Exit
EXIT;
```

#### **Method 2: One-Line Commands**

```bash
# View conversations
mysql -u root -p llm_chat -e "SELECT * FROM conversations;"

# View messages (with truncated content)
mysql -u root -p llm_chat -e "SELECT id, conversation_id, role, LEFT(content, 50) as content, created_at FROM messages;"

# View table structures
mysql -u root -p llm_chat -e "DESCRIBE conversations;"
mysql -u root -p llm_chat -e "DESCRIBE messages;"
```

#### **Method 3: Pretty Formatted Output**

```bash
mysql -u root -p llm_chat << 'EOF'
-- Conversations Table
SELECT 
    id as 'ID',
    user_id as 'User ID',
    title as 'Title',
    created_at as 'Created',
    updated_at as 'Updated'
FROM conversations
ORDER BY created_at DESC;

-- Messages Table
SELECT 
    id as 'ID',
    conversation_id as 'Conv ID',
    role as 'Role',
    LEFT(content, 60) as 'Content',
    created_at as 'Created'
FROM messages
ORDER BY conversation_id, created_at;

-- Statistics
SELECT 
    'Conversations' as 'Table',
    COUNT(*) as 'Count'
FROM conversations
UNION ALL
SELECT 
    'Messages',
    COUNT(*)
FROM messages;
EOF
```

---

### **Step 6: For Screenshots** 📸

#### **Option A: Terminal Screenshot (Good)**

Run this command and screenshot the output:

```bash
mysql -u root -p llm_chat << 'EOF'
-- Show database and tables
SELECT DATABASE();
SHOW TABLES;

-- Conversations Table
SELECT * FROM conversations;

-- Messages Table  
SELECT 
    id,
    conversation_id,
    role,
    LEFT(content, 100) as content,
    created_at
FROM messages;
EOF
```

#### **Option B: MySQL Workbench (Best for Screenshots)**

1. **Download MySQL Workbench:**
   ```bash
   brew install --cask mysqlworkbench
   ```

2. **Open MySQL Workbench:**
   - Connect to localhost
   - Username: `root`
   - Password: (your MySQL password)

3. **View Tables:**
   - Select `llm_chat` database
   - Click on `conversations` table
   - Click on `messages` table
   - **📸 Screenshot each table view**

#### **Option C: phpMyAdmin (Web-based)**

```bash
# Install phpMyAdmin (optional)
brew install phpmyadmin

# Or use Sequel Pro (Mac app)
brew install --cask sequel-pro
```

---

### **Step 7: Export Data (For Documentation)**

```bash
# Export conversations table
mysql -u root -p llm_chat -e "SELECT * FROM conversations;" > conversations_export.txt

# Export messages table
mysql -u root -p llm_chat -e "SELECT * FROM messages;" > messages_export.txt

# Create SQL dump
mysqldump -u root -p llm_chat > llm_chat_backup.sql
```

---

## 🎯 **Quick Reference: SQL Queries for Screenshots**

### Show Table Structure:
```sql
DESCRIBE conversations;
DESCRIBE messages;
```

### Show All Data:
```sql
-- Conversations
SELECT * FROM conversations;

-- Messages
SELECT * FROM messages;
```

### Show Data with Details:
```sql
-- Conversations with message count
SELECT 
    c.id,
    c.user_id,
    c.title,
    COUNT(m.id) as message_count,
    c.created_at
FROM conversations c
LEFT JOIN messages m ON c.id = m.conversation_id
GROUP BY c.id;

-- Messages with conversation titles
SELECT 
    m.id,
    m.conversation_id,
    c.title as conversation,
    m.role,
    m.content,
    m.created_at
FROM messages m
JOIN conversations c ON m.conversation_id = c.id
ORDER BY m.conversation_id, m.created_at;
```

---

## 📸 **Screenshot Checklist for MySQL**

You need these **4 screenshots**:

- [ ] **Screenshot 1:** `SHOW TABLES;` output (showing conversations and messages)
- [ ] **Screenshot 2:** `SELECT * FROM conversations;` (all conversation rows)
- [ ] **Screenshot 3:** `SELECT * FROM messages;` (all message rows)
- [ ] **Screenshot 4:** Table structure `DESCRIBE conversations;` and `DESCRIBE messages;`

---

## 🔧 **Troubleshooting**

### Problem: "Access denied for user 'root'"
**Solution:** Check your MySQL password in `.env` file

### Problem: "Unknown database 'llm_chat'"
**Solution:** Create it:
```bash
mysql -u root -p -e "CREATE DATABASE llm_chat;"
```

### Problem: "No data in tables"
**Solution:** Use Postman or curl to create conversations first

### Problem: Backend won't start with MySQL
**Solution:** Make sure:
1. MySQL is running: `brew services list | grep mysql`
2. Password in `.env` is correct
3. Database `llm_chat` exists

---

## ✅ **Complete Workflow**

```bash
# 1. Update .env to use MySQL
nano /Users/spartan/Desktop/HW5-Agentic/backend/.env
# Change DATABASE_URL to MySQL connection string

# 2. Create database (if not exists)
mysql -u root -p -e "CREATE DATABASE llm_chat;"

# 3. Start backend
cd /Users/spartan/Desktop/HW5-Agentic/backend
PYTHONPATH=/Users/spartan/Desktop/HW5-Agentic/backend ./venv/bin/python -m app.main

# 4. Create test data (in another terminal)
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "message": "Hello!", "title": "Test"}'

# 5. View MySQL data
mysql -u root -p llm_chat -e "SELECT * FROM conversations; SELECT * FROM messages;"
```

---

**Choose your preferred method and take those MySQL screenshots! 📸**
