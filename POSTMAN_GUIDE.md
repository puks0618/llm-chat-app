# 📮 Postman API Testing Guide

## Method 1: Import Collection (Easiest)

### Step 1: Import the Collection File
1. Open Postman
2. Click **"Import"** (top left corner)
3. Click **"files"** tab
4. Select: `/Users/spartan/Desktop/HW5-Agentic/LLM_Chat_API.postman_collection.json`
5. Click **"Import"**

✅ Done! All endpoints are now ready to test.

---

## Method 2: Import from OpenAPI/Swagger

### Step 1: Get OpenAPI Spec
1. Make sure your backend is running: `http://localhost:8000`
2. In Postman, click **"Import"**
3. Select **"Link"** tab
4. Paste: `http://localhost:8000/openapi.json`
5. Click **"Continue"** → **"Import"**

✅ Your entire API is now imported!

---

## Method 3: Manual Setup

If you prefer to create requests manually:

### Request 1: Health Check
- **Method:** GET
- **URL:** `http://localhost:8000/health`
- **Headers:** None needed
- **Body:** None
- **Expected Response:**
```json
{
  "status": "healthy"
}
```

---

### Request 2: Start New Conversation
- **Method:** POST
- **URL:** `http://localhost:8000/ai/chat`
- **Headers:** 
  - Content-Type: `application/json`
- **Body (raw JSON):**
```json
{
  "user_id": 1,
  "message": "What is FastAPI?",
  "title": "Learning FastAPI"
}
```
- **Expected Response:**
```json
{
  "conversation_id": 1,
  "reply": "FastAPI is a modern, fast web framework..."
}
```

---

### Request 3: Continue Conversation
- **Method:** POST
- **URL:** `http://localhost:8000/ai/chat`
- **Headers:** 
  - Content-Type: `application/json`
- **Body (raw JSON):**
```json
{
  "user_id": 1,
  "message": "Can you show me an example?",
  "conversation_id": 1
}
```
- **Expected Response:**
```json
{
  "conversation_id": 1,
  "reply": "Here's a simple FastAPI example..."
}
```

---

### Request 4: Get All Conversations
- **Method:** GET
- **URL:** `http://localhost:8000/ai/conversations?user_id=1`
- **Headers:** None needed
- **Body:** None
- **Expected Response:**
```json
[
  {
    "id": 1,
    "user_id": 1,
    "title": "Learning FastAPI",
    "created_at": "2025-10-05T10:30:00",
    "updated_at": "2025-10-05T10:35:00"
  }
]
```

---

### Request 5: Get Messages from Conversation
- **Method:** GET
- **URL:** `http://localhost:8000/ai/messages/1`
- **Headers:** None needed
- **Body:** None
- **Expected Response:**
```json
{
  "conversation_id": 1,
  "messages": [
    {
      "id": 1,
      "role": "user",
      "content": "What is FastAPI?",
      "created_at": "2025-10-05T10:30:00"
    },
    {
      "id": 2,
      "role": "assistant",
      "content": "FastAPI is a modern...",
      "created_at": "2025-10-05T10:30:05"
    }
  ]
}
```

---

## 📸 Taking Screenshots in Postman

For your submission, capture these screenshots:

### Screenshot 1: Collection Overview
- Show the imported collection with all endpoints listed

### Screenshot 2: POST /ai/chat - New Conversation
- Request tab showing:
  - URL and method
  - Headers
  - Body (JSON)
- Response tab showing:
  - Status: 200 OK
  - Response body with conversation_id and reply
  - Response time

### Screenshot 3: POST /ai/chat - Continue Conversation
- Similar to above but with conversation_id in request

### Screenshot 4: GET /ai/conversations
- Request with query parameter
- Response showing list of conversations

### Screenshot 5: GET /ai/messages/{id}
- Request with conversation_id in URL
- Response showing all messages

---

## 💡 Postman Tips

### 1. Save Requests
After testing, click **"Save"** to keep your requests in a collection.

### 2. Use Variables
Create environment variables for:
- `base_url`: `http://localhost:8000`
- `user_id`: `1`

Then use: `{{base_url}}/ai/chat` instead of full URL

### 3. Create Tests
Add tests in the "Tests" tab:
```javascript
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Response has conversation_id", function () {
    var jsonData = pm.response.json();
    pm.expect(jsonData).to.have.property('conversation_id');
});
```

### 4. Use Console
View console (bottom of screen) to see detailed request/response logs.

---

## 🆚 Swagger UI vs Postman

| Feature | Swagger UI | Postman |
|---------|-----------|---------|
| **Built-in** | ✅ Yes | ❌ Need to install |
| **API Documentation** | ✅ Auto-generated | ⚠️ Manual |
| **Save Requests** | ❌ No | ✅ Yes |
| **Collections** | ❌ No | ✅ Yes |
| **Testing** | ⚠️ Basic | ✅ Advanced |
| **Team Sharing** | ⚠️ Limited | ✅ Easy |
| **Best For** | Quick testing, Docs | Professional testing |

---

## 🚀 Quick Start Commands

### Using Swagger UI (Recommended for Screenshots)
1. Open: `http://localhost:8000/docs`
2. Test endpoints directly
3. Screenshot each response

### Using Postman
1. Import collection: `LLM_Chat_API.postman_collection.json`
2. Test each request
3. Screenshot request + response

---

## 🎯 For Your Submission

**Easiest Approach:**
1. Use **Swagger UI** for screenshots (cleaner, built-in)
2. Open `http://localhost:8000/docs`
3. Test each endpoint using "Try it out"
4. Screenshot showing:
   - Request parameters/body
   - Status code
   - Response body

**Alternative:**
- Use Postman if you prefer
- Make sure to show both request and response in screenshots

---

## ✅ Checklist

- [ ] Backend running on http://localhost:8000
- [ ] Swagger UI accessible at http://localhost:8000/docs
- [ ] Postman installed (if using Postman)
- [ ] Collection imported
- [ ] All 5 endpoints tested
- [ ] Screenshots taken with visible:
  - Request details
  - Status code (200 OK)
  - Response body

---

**Both tools work great! Choose whichever you're more comfortable with for screenshots. Swagger UI is simpler and faster for this purpose.** 🎉
