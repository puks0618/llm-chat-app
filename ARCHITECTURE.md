# LLM Chat Application Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                           USER BROWSER                              │
│                       http://localhost:3000                         │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             │ HTTP Requests
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│                        REACT FRONTEND                                │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐ │
│  │ ConversationList │  │   MessageList    │  │  MessageInput    │ │
│  │   Component      │  │    Component     │  │   Component      │ │
│  └────────┬─────────┘  └────────┬─────────┘  └────────┬─────────┘ │
│           │                     │                      │            │
│           └─────────────────────┼──────────────────────┘            │
│                                 │                                   │
│                    ┌────────────▼────────────┐                      │
│                    │   Redux Store           │                      │
│                    │  (chatSlice)            │                      │
│                    │                         │                      │
│                    │  • conversations        │                      │
│                    │  • messages             │                      │
│                    │  • currentConvId        │                      │
│                    │  • loading/error        │                      │
│                    └────────────┬────────────┘                      │
│                                 │                                   │
│                    ┌────────────▼────────────┐                      │
│                    │   Async Thunks          │                      │
│                    │  (Redux Toolkit)        │                      │
│                    │                         │                      │
│                    │  • fetchConversations   │                      │
│                    │  • fetchMessages        │                      │
│                    │  • sendMessage          │                      │
│                    └────────────┬────────────┘                      │
│                                 │                                   │
│                    ┌────────────▼────────────┐                      │
│                    │   Axios API Client      │                      │
│                    │   (chatAPI.js)          │                      │
│                    └────────────┬────────────┘                      │
│                                 │                                   │
└─────────────────────────────────┼───────────────────────────────────┘
                                  │
                                  │ HTTP/REST API
                                  │ (localhost:8000)
                                  ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      FASTAPI BACKEND                                 │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                       main.py                                 │  │
│  │  • CORS Configuration                                         │  │
│  │  • Router Registration                                        │  │
│  │  • Startup Events                                             │  │
│  └────────────────────────┬─────────────────────────────────────┘  │
│                            │                                         │
│  ┌────────────────────────▼─────────────────────────────────────┐  │
│  │                    /ai Router                                 │  │
│  │  ┌──────────────────────────────────────────────────────┐    │  │
│  │  │ POST /ai/chat                                        │    │  │
│  │  │  • Validate input (ChatIn schema)                    │    │  │
│  │  │  • Create/get conversation                           │    │  │
│  │  │  • Save user message                                 │    │  │
│  │  │  • Get conversation history                          │    │  │
│  │  │  • Call Ollama API ──────────────────────┐           │    │  │
│  │  │  • Save assistant reply                  │           │    │  │
│  │  │  • Return ChatOut response               │           │    │  │
│  │  └──────────────────────────────────────────┼───────────┘    │  │
│  │  ┌──────────────────────────────────────────┘───────────┐    │  │
│  │  │ GET /ai/conversations?user_id=X                      │    │  │
│  │  │  • Query DB for user's conversations                 │    │  │
│  │  │  • Return ConversationOut list                       │    │  │
│  │  └──────────────────────────────────────────────────────┘    │  │
│  │  ┌──────────────────────────────────────────────────────┐    │  │
│  │  │ GET /ai/messages/{conversation_id}                   │    │  │
│  │  │  • Query DB for messages                             │    │  │
│  │  │  • Return MessagesOut response                       │    │  │
│  │  └──────────────────────────────────────────────────────┘    │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                       │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                    SQLAlchemy Models                          │  │
│  │  ┌─────────────────┐              ┌─────────────────┐        │  │
│  │  │  Conversation   │              │    Message      │        │  │
│  │  │  • id           │◄─────────────┤ • id            │        │  │
│  │  │  • user_id      │ one-to-many  │ • conv_id (FK)  │        │  │
│  │  │  • title        │              │ • role (enum)   │        │  │
│  │  │  • created_at   │              │ • content       │        │  │
│  │  │  • updated_at   │              │ • created_at    │        │  │
│  │  └─────────────────┘              └─────────────────┘        │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                       │
└─────────┬─────────────────────────────────────────┬─────────────────┘
          │                                         │
          │                                         │ HTTP POST
          │                                         │ (async httpx)
          ▼                                         ▼
┌─────────────────────┐              ┌──────────────────────────────┐
│   MySQL Database    │              │      Ollama Service          │
│   (localhost:3306)  │              │   (localhost:11434)          │
├─────────────────────┤              ├──────────────────────────────┤
│                     │              │                              │
│  • conversations    │              │  Model: llama3.1             │
│    table            │              │                              │
│                     │              │  Endpoint:                   │
│  • messages         │              │  /api/generate               │
│    table            │              │                              │
│                     │              │  Input:                      │
│                     │              │  • model name                │
│                     │              │  • prompt (with context)     │
│                     │              │  • stream: false             │
│                     │              │                              │
│                     │              │  Output:                     │
│                     │              │  • response text             │
│                     │              │                              │
└─────────────────────┘              └──────────────────────────────┘


DATA FLOW EXAMPLE
═════════════════

1. User types message in MessageInput component
2. Redux dispatch: sendMessage({ userId, message, conversationId })
3. Axios POST to /ai/chat with ChatIn payload
4. FastAPI validates request with Pydantic
5. Backend saves user Message to MySQL
6. Backend fetches conversation history from MySQL
7. Backend calls Ollama API with prompt + context
8. Ollama returns AI-generated response
9. Backend saves assistant Message to MySQL
10. Backend returns ChatOut response
11. Redux updates state with new messages
12. React components re-render with new messages
13. UI displays user message and AI reply


API ENDPOINTS SUMMARY
═════════════════════

POST   /ai/chat                 → Send message / start conversation
GET    /ai/conversations        → List user's conversations
GET    /ai/messages/{id}        → Get conversation messages
GET    /health                  → Health check
GET    /docs                    → Swagger API documentation


TECHNOLOGY STACK
════════════════

Frontend:
- React 18
- Redux Toolkit
- Axios
- CSS3

Backend:
- FastAPI
- SQLAlchemy
- PyMySQL
- httpx
- Pydantic
- Uvicorn

Database:
- MySQL 8.0+

LLM:
- Ollama
- llama3.1 model


FILE ORGANIZATION
═════════════════

backend/app/
  - main.py          → FastAPI app, CORS, startup
  - models.py        → SQLAlchemy models (Conversation, Message)
  - schemas.py       → Pydantic schemas (validation)
  - database.py      → DB config, session management
  - routers/ai.py    → AI chat endpoints

frontend/src/
  - App.js           → Main component
  - index.js         → React entry, Redux Provider
  - store/
    - store.js       → Redux store
    - chatSlice.js   → Chat state, thunks
  - components/
    - ConversationList.js
    - MessageList.js
    - MessageInput.js
  - api/
    - chatAPI.js     → Axios client
```
