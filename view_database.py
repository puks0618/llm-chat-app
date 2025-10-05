#!/usr/bin/env python3
"""
View Database Tables - Simple Script
Run this after creating conversations via API
"""

import sqlite3
import os
import sys

db_path = 'backend/llm_chat.db'

if not os.path.exists(db_path):
    print(f"\n❌ Database not found at {db_path}")
    print("\n📝 The database will be created when you:")
    print("   1. Start the backend server")
    print("   2. Make your first API call (e.g., POST /ai/chat)")
    print("\n🚀 Quick start:")
    print("   cd /Users/spartan/Desktop/HW5-Agentic/backend")
    print("   PYTHONPATH=/Users/spartan/Desktop/HW5-Agentic/backend ./venv/bin/python -m app.main")
    print("\n   Then use Postman to create a conversation!")
    sys.exit(1)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("\n" + "=" * 120)
print(" " * 45 + "📊 DATABASE TABLES VIEW")
print("=" * 120 + "\n")

# CONVERSATIONS TABLE
print("┌" + "─" * 118 + "┐")
print("│" + " " * 50 + "CONVERSATIONS TABLE" + " " * 49 + "│")
print("├" + "─" * 118 + "┤")

cursor.execute("SELECT * FROM conversations")
conversations = cursor.fetchall()

if conversations:
    print(f"│ {'ID':<5} │ {'User ID':<10} │ {'Title':<45} │ {'Created At':<22} │ {'Updated At':<22} │")
    print("├" + "─" * 118 + "┤")
    for row in conversations:
        conv_id, user_id, title, created_at, updated_at = row
        title_display = (title[:42] + "...") if len(title) > 45 else title
        print(f"│ {conv_id:<5} │ {user_id:<10} │ {title_display:<45} │ {created_at:<22} │ {updated_at:<22} │")
    print("└" + "─" * 118 + "┘")
    print(f"\n✅ Total Conversations: {len(conversations)}\n")
else:
    print("│" + " " * 50 + "No data found" + " " * 55 + "│")
    print("└" + "─" * 118 + "┘")
    print("\n⚠️  No conversations yet. Use the API to create some!\n")

# MESSAGES TABLE
print("┌" + "─" * 118 + "┐")
print("│" + " " * 53 + "MESSAGES TABLE" + " " * 51 + "│")
print("├" + "─" * 118 + "┤")

cursor.execute("SELECT * FROM messages")
messages = cursor.fetchall()

if messages:
    print(f"│ {'ID':<5} │ {'Conv ID':<8} │ {'Role':<10} │ {'Content':<65} │ {'Created At':<22} │")
    print("├" + "─" * 118 + "┤")
    for row in messages:
        msg_id, conv_id, role, content, created_at = row
        content_display = (content[:62] + "...") if len(content) > 65 else content
        print(f"│ {msg_id:<5} │ {conv_id:<8} │ {role:<10} │ {content_display:<65} │ {created_at:<22} │")
    print("└" + "─" * 118 + "┘")
    print(f"\n✅ Total Messages: {len(messages)}\n")
else:
    print("│" + " " * 50 + "No data found" + " " * 55 + "│")
    print("└" + "─" * 118 + "┘")
    print("\n⚠️  No messages yet. Use the API to create some!\n")

# STATISTICS
print("=" * 120)
print(" " * 50 + "📈 DATABASE STATISTICS")
print("=" * 120)

cursor.execute("SELECT COUNT(*) FROM conversations")
conv_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM messages")
msg_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(DISTINCT user_id) FROM conversations")
user_count = cursor.fetchone()[0]

print(f"""
    • Total Conversations: {conv_count}
    • Total Messages: {msg_count}
    • Unique Users: {user_count}
    • Avg Messages per Conversation: {msg_count / conv_count if conv_count > 0 else 0:.1f}
""")
print("=" * 120 + "\n")

conn.close()

print("📸 Screenshot this output for your submission!\n")
