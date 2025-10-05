from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List
from enum import Enum


class RoleEnum(str, Enum):
    user = "user"
    assistant = "assistant"
    system = "system"


# Input Schemas
class ChatIn(BaseModel):
    user_id: int
    message: str
    conversation_id: Optional[int] = None
    title: Optional[str] = None


# Output Schemas
class ChatOut(BaseModel):
    conversation_id: int
    reply: str

    class Config:
        from_attributes = True


class ChatMessageOut(BaseModel):
    id: int
    role: RoleEnum
    content: str
    created_at: datetime

    class Config:
        from_attributes = True


class ConversationOut(BaseModel):
    id: int
    user_id: int
    title: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class MessagesOut(BaseModel):
    conversation_id: int
    messages: List[ChatMessageOut]

    class Config:
        from_attributes = True
