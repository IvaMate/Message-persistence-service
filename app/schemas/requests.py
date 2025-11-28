from pydantic import BaseModel, Field, field_validator
from uuid import UUID
from typing import Optional
from .base import MessageBase

class MessageCreate(MessageBase):
    message_id: Optional[UUID] = None

class MessageUpdate(BaseModel):
    content: Optional[str] = Field(None, min_length=1)
    rating: Optional[bool] = None

    @field_validator('content')
    @classmethod
    def content_must_not_be_empty(cls, v: str):
        if v is not None and not v.strip():
            raise ValueError("Content cannot be empty whitespace")
        return v
