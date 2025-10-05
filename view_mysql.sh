#!/bin/bash

# MySQL Database Viewer Script
# View tables and rows in llm_chat database

echo "🗄️  MySQL Database Viewer for LLM Chat"
echo "========================================="
echo ""

# Check if MySQL is installed
if ! command -v mysql &> /dev/null; then
    echo "❌ MySQL is not installed or not in PATH"
    exit 1
fi

# Prompt for password
echo "Enter MySQL root password:"
read -s MYSQL_PASSWORD
echo ""

# Check if database exists
echo "Checking if llm_chat database exists..."
DB_EXISTS=$(mysql -u root -p"$MYSQL_PASSWORD" -e "SHOW DATABASES LIKE 'llm_chat';" 2>/dev/null | grep llm_chat)

if [ -z "$DB_EXISTS" ]; then
    echo "❌ Database 'llm_chat' does not exist."
    echo ""
    echo "Would you like to create it? (y/n)"
    read -r CREATE_DB
    if [ "$CREATE_DB" = "y" ]; then
        mysql -u root -p"$MYSQL_PASSWORD" -e "CREATE DATABASE llm_chat CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
        echo "✅ Database created!"
        echo "⚠️  Start your backend to create tables, then run this script again."
        exit 0
    else
        exit 1
    fi
fi

echo "✅ Database exists!"
echo ""

# Show tables
echo "📋 Tables in llm_chat database:"
echo "================================"
mysql -u root -p"$MYSQL_PASSWORD" llm_chat -e "SHOW TABLES;"
echo ""

# Check if tables exist
TABLES=$(mysql -u root -p"$MYSQL_PASSWORD" llm_chat -e "SHOW TABLES;" 2>/dev/null | grep -v "Tables_in")

if [ -z "$TABLES" ]; then
    echo "⚠️  No tables found. Start your backend server to create tables."
    exit 0
fi

# View conversations table
echo "📊 CONVERSATIONS TABLE:"
echo "======================="
mysql -u root -p"$MYSQL_PASSWORD" llm_chat << 'EOF'
SELECT 
    id as 'ID',
    user_id as 'User ID',
    title as 'Title',
    created_at as 'Created At',
    updated_at as 'Updated At'
FROM conversations
ORDER BY created_at DESC;
EOF
echo ""

# View messages table
echo "💬 MESSAGES TABLE:"
echo "=================="
mysql -u root -p"$MYSQL_PASSWORD" llm_chat << 'EOF'
SELECT 
    id as 'ID',
    conversation_id as 'Conv ID',
    role as 'Role',
    LEFT(content, 80) as 'Content (truncated)',
    created_at as 'Created At'
FROM messages
ORDER BY conversation_id, created_at;
EOF
echo ""

# Statistics
echo "📈 STATISTICS:"
echo "=============="
mysql -u root -p"$MYSQL_PASSWORD" llm_chat << 'EOF'
SELECT 
    (SELECT COUNT(*) FROM conversations) as 'Total Conversations',
    (SELECT COUNT(*) FROM messages) as 'Total Messages',
    (SELECT COUNT(DISTINCT user_id) FROM conversations) as 'Unique Users';
EOF
echo ""

echo "✅ Done! Screenshot this output for your submission."
