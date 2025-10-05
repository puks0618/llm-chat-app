# LLM Chat Application (Ollama + FastAPI + React)

A full-stack chat application that integrates Ollama LLM with a FastAPI backend and React frontend using Redux Toolkit for state management.

## 🏗️ Architecture

### Backend (FastAPI)
- **Database Models**: SQLAlchemy models for Conversations and Messages
- **API Endpoints**: RESTful API for chat operations
- **LLM Integration**: Async communication with Ollama API
- **Database**: MySQL with PyMySQL driver

### Frontend (React)
- **State Management**: Redux Toolkit with async thunks
- **UI Components**: Conversation list, message display, and input
- **API Integration**: Axios for HTTP requests
- **Styling**: Custom CSS with modern design

## 📋 Prerequisites

- Python 3.8+
- Node.js 16+ and npm
- MySQL 8.0+
- Ollama installed and running

## 🚀 Setup Instructions

### 1. Ollama Setup

First, install and set up Ollama:

```bash
# Install Ollama (macOS)
brew install ollama

# Start Ollama service
ollama serve

# In a new terminal, pull the llama3.1 model
ollama pull llama3.1
```

### 2. Database Setup

Create the MySQL database:

```bash
mysql -u root -p
```

```sql
CREATE DATABASE llm_chat CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EXIT;
```

### 3. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate  # On Windows

# Install dependencies
pip install -r requirements.txt

# Copy environment file and configure
cp .env.example .env

# Edit .env with your MySQL credentials
# DATABASE_URL=mysql+pymysql://root:your_password@localhost:3306/llm_chat

# Run the backend server
python -m app.main
```

The backend will be available at `http://localhost:8000`

API documentation will be available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### 4. Frontend Setup

```bash
# Navigate to frontend directory (in a new terminal)
cd frontend

# Install dependencies
npm install

# Start the development server
npm start
```

The frontend will be available at `http://localhost:3000`

## 📚 API Endpoints

### POST /ai/chat
Start or continue a conversation with the LLM.

**Request Body:**
```json
{
  "user_id": 1,
  "message": "Hello, how are you?",
  "conversation_id": null,  // Optional: omit for new conversation
  "title": "My First Chat"   // Optional: custom title for new conversation
}
```

**Response:**
```json
{
  "conversation_id": 1,
  "reply": "Hello! I'm doing well, thank you for asking. How can I help you today?"
}
```

### GET /ai/conversations
Get all conversations for a user.

**Query Parameters:**
- `user_id` (required): User ID

**Response:**
```json
[
  {
    "id": 1,
    "user_id": 1,
    "title": "My First Chat",
    "created_at": "2025-10-05T10:30:00",
    "updated_at": "2025-10-05T10:35:00"
  }
]
```

### GET /ai/messages/{conversation_id}
Get all messages in a conversation.

**Response:**
```json
{
  "conversation_id": 1,
  "messages": [
    {
      "id": 1,
      "role": "user",
      "content": "Hello, how are you?",
      "created_at": "2025-10-05T10:30:00"
    },
    {
      "id": 2,
      "role": "assistant",
      "content": "Hello! I'm doing well, thank you for asking. How can I help you today?",
      "created_at": "2025-10-05T10:30:05"
    }
  ]
}
```

## 🧪 Testing with cURL

### 1. Start a New Conversation

```bash
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "message": "What is the capital of France?",
    "title": "Geography Questions"
  }'
```

**Expected Response:**
```json
{
  "conversation_id": 1,
  "reply": "The capital of France is Paris. It is not only the capital but also the largest city..."
}
```

### 2. Continue an Existing Conversation

```bash
curl -X POST http://localhost:8000/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "message": "What about Germany?",
    "conversation_id": 1
  }'
```

**Expected Response:**
```json
{
  "conversation_id": 1,
  "reply": "The capital of Germany is Berlin. It became the capital after German reunification..."
}
```

### 3. List All Conversations

```bash
curl -X GET "http://localhost:8000/ai/conversations?user_id=1"
```

**Expected Response:**
```json
[
  {
    "id": 1,
    "user_id": 1,
    "title": "Geography Questions",
    "created_at": "2025-10-05T10:30:00",
    "updated_at": "2025-10-05T10:35:00"
  }
]
```

### 4. Fetch Messages from a Conversation

```bash
curl -X GET http://localhost:8000/ai/messages/1
```

**Expected Response:**
```json
{
  "conversation_id": 1,
  "messages": [
    {
      "id": 1,
      "role": "user",
      "content": "What is the capital of France?",
      "created_at": "2025-10-05T10:30:00"
    },
    {
      "id": 2,
      "role": "assistant",
      "content": "The capital of France is Paris...",
      "created_at": "2025-10-05T10:30:05"
    },
    {
      "id": 3,
      "role": "user",
      "content": "What about Germany?",
      "created_at": "2025-10-05T10:35:00"
    },
    {
      "id": 4,
      "role": "assistant",
      "content": "The capital of Germany is Berlin...",
      "created_at": "2025-10-05T10:35:05"
    }
  ]
}
```

### 5. Health Check

```bash
curl -X GET http://localhost:8000/health
```

**Expected Response:**
```json
{
  "status": "healthy"
}
```

## 🎨 Frontend Features

- **Conversation List**: View all your past conversations in the sidebar
- **New Chat**: Start a new conversation with a single click
- **Message Display**: Clean, chat-style interface with user and assistant messages
- **Real-time Updates**: Redux state management for instant UI updates
- **Loading States**: Visual feedback while waiting for responses
- **Error Handling**: User-friendly error messages
- **Responsive Design**: Works on desktop and mobile devices

## 📁 Project Structure

```
HW5-Agentic/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI application entry point
│   │   ├── database.py          # Database configuration
│   │   ├── models.py            # SQLAlchemy models
│   │   ├── schemas.py           # Pydantic schemas
│   │   └── routers/
│   │       ├── __init__.py
│   │       └── ai.py            # AI chat endpoints
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── api/
│   │   │   └── chatAPI.js       # Axios API client
│   │   ├── components/
│   │   │   ├── ConversationList.js
│   │   │   ├── MessageList.js
│   │   │   └── MessageInput.js
│   │   ├── store/
│   │   │   ├── store.js         # Redux store configuration
│   │   │   └── chatSlice.js     # Chat state slice
│   │   ├── App.js               # Main application component
│   │   ├── App.css              # Application styles
│   │   ├── index.js             # React entry point
│   │   └── index.css            # Global styles
│   └── package.json
└── README.md
```

## 🔧 Configuration

### Backend Environment Variables

Edit `backend/.env`:

```env
DATABASE_URL=mysql+pymysql://root:password@localhost:3306/llm_chat
OLLAMA_API_URL=http://localhost:11434/api/generate
OLLAMA_MODEL=llama3.1
```

### Frontend API Configuration

Edit `frontend/src/api/chatAPI.js` to change the backend URL:

```javascript
const API_BASE_URL = 'http://localhost:8000';
```

## 🐛 Troubleshooting

### Ollama Connection Issues

If you get "Ollama API error", ensure:
1. Ollama service is running: `ollama serve`
2. Model is downloaded: `ollama pull llama3.1`
3. Test Ollama directly: `ollama run llama3.1 "Hello"`

### Database Connection Issues

If you get database errors:
1. Verify MySQL is running
2. Check credentials in `.env`
3. Ensure database exists: `CREATE DATABASE llm_chat;`
4. Test connection: `mysql -u root -p llm_chat`

### CORS Issues

If frontend can't connect to backend:
1. Check backend is running on port 8000
2. Verify CORS settings in `backend/app/main.py`
3. Check browser console for detailed errors

### Port Already in Use

If port 8000 or 3000 is already in use:
- Backend: Change port in `uvicorn.run()` in `main.py`
- Frontend: Create `.env` file with `PORT=3001`

## 🚀 Deployment Considerations

### Backend
- Use production WSGI server (Gunicorn with Uvicorn workers)
- Configure environment variables securely
- Set up database migrations with Alembic
- Enable HTTPS
- Configure proper CORS origins

### Frontend
- Build for production: `npm run build`
- Serve with nginx or similar
- Update API_BASE_URL to production backend
- Enable HTTPS

## 📝 Future Enhancements

- User authentication and authorization
- Message editing and deletion
- Conversation search and filtering
- File upload support
- Streaming responses from LLM
- Multiple LLM model selection
- Dark/light theme toggle
- Export conversation history
- Message reactions and favorites

## 📄 License

This project is provided as-is for educational purposes.

## 🤝 Contributing

Feel free to submit issues and enhancement requests!
