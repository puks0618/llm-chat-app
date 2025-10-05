from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Conversation, Message, RoleEnum
from app.schemas import ChatIn, ChatOut, ConversationOut, MessagesOut, ChatMessageOut
import httpx
from datetime import datetime
from typing import List

router = APIRouter(prefix="/ai", tags=["AI Chat"])

# Ollama API configuration
OLLAMA_API_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.1"


async def call_ollama(prompt: str, conversation_history: List[dict] = None) -> str:
    """
    Call Ollama API to generate a response.
    
    Args:
        prompt: The user's message
        conversation_history: List of previous messages for context
    
    Returns:
        Generated response from the LLM
    """
    # Build the full prompt with conversation history
    full_prompt = ""
    if conversation_history:
        for msg in conversation_history:
            role = msg["role"]
            content = msg["content"]
            full_prompt += f"{role.capitalize()}: {content}\n"
    full_prompt += f"User: {prompt}\nAssistant:"

    async with httpx.AsyncClient(timeout=60.0) as client:
        try:
            response = await client.post(
                OLLAMA_API_URL,
                json={
                    "model": OLLAMA_MODEL,
                    "prompt": full_prompt,
                    "stream": False
                }
            )
            response.raise_for_status()
            result = response.json()
            return result.get("response", "").strip()
        except httpx.HTTPError as e:
            raise HTTPException(status_code=503, detail=f"Ollama API error: {str(e)}")


@router.post("/chat", response_model=ChatOut)
async def chat(chat_input: ChatIn, db: Session = Depends(get_db)):
    """
    Handle chat messages. Creates a new conversation or continues an existing one.
    
    - Saves user message
    - Calls Ollama for response
    - Saves assistant reply
    - Returns the response
    """
    conversation = None
    
    # Check if conversation exists or create new one
    if chat_input.conversation_id:
        conversation = db.query(Conversation).filter(
            Conversation.id == chat_input.conversation_id
        ).first()
        
        if not conversation:
            raise HTTPException(status_code=404, detail="Conversation not found")
        
        # Update the conversation timestamp
        conversation.updated_at = datetime.utcnow()
    else:
        # Create new conversation
        title = chat_input.title or f"Chat {datetime.utcnow().strftime('%Y-%m-%d %H:%M')}"
        conversation = Conversation(
            user_id=chat_input.user_id,
            title=title
        )
        db.add(conversation)
        db.commit()
        db.refresh(conversation)
    
    # Save user message
    user_message = Message(
        conversation_id=conversation.id,
        role=RoleEnum.user,
        content=chat_input.message
    )
    db.add(user_message)
    db.commit()
    
    # Get conversation history for context
    previous_messages = db.query(Message).filter(
        Message.conversation_id == conversation.id
    ).order_by(Message.created_at).all()
    
    conversation_history = [
        {"role": msg.role.value, "content": msg.content}
        for msg in previous_messages[:-1]  # Exclude the just-added user message
    ]
    
    # Call Ollama for response
    try:
        assistant_reply = await call_ollama(chat_input.message, conversation_history)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating response: {str(e)}")
    
    # Save assistant message
    assistant_message = Message(
        conversation_id=conversation.id,
        role=RoleEnum.assistant,
        content=assistant_reply
    )
    db.add(assistant_message)
    db.commit()
    
    return ChatOut(
        conversation_id=conversation.id,
        reply=assistant_reply
    )


@router.get("/conversations", response_model=List[ConversationOut])
async def get_conversations(user_id: int, db: Session = Depends(get_db)):
    """
    Get all conversations for a specific user.
    """
    conversations = db.query(Conversation).filter(
        Conversation.user_id == user_id
    ).order_by(Conversation.updated_at.desc()).all()
    
    return conversations


@router.get("/messages/{conversation_id}", response_model=MessagesOut)
async def get_messages(conversation_id: int, db: Session = Depends(get_db)):
    """
    Get all messages in a specific conversation.
    """
    # Check if conversation exists
    conversation = db.query(Conversation).filter(
        Conversation.id == conversation_id
    ).first()
    
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    # Get all messages
    messages = db.query(Message).filter(
        Message.conversation_id == conversation_id
    ).order_by(Message.created_at).all()
    
    return MessagesOut(
        conversation_id=conversation_id,
        messages=messages
    )
