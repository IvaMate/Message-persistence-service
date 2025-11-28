from pydantic import BaseModel, Field, field_validator, model_validator
from uuid import UUID
from datetime import datetime, timezone
from typing import Optional
import enum

class RoleEnum(str, enum.Enum):
    ai = "ai"
    user = "user"

class MessageBase(BaseModel):
    chat_id: UUID
    content: str = Field(..., min_length=1, max_length=10000) 
    rating: Optional[bool] = None
    sent_at: datetime
    role: RoleEnum

    @field_validator('content')
    @classmethod
    def validate_no_profanity(cls, v: str):
        forbidden_words = ["spam", "virus"]
        if any(word in v.lower() for word in forbidden_words):
            raise ValueError("Message contains forbidden words")
        return v

    @field_validator('sent_at')
    @classmethod
    def validate_time(cls, v: datetime):
        if v.tzinfo is None:
            v = v.replace(tzinfo=timezone.utc)

        if v > datetime.now(timezone.utc):
            raise ValueError("Cannot archive messages from the future")
            
        return v

    @model_validator(mode='after')
    def check_rating_logic(self):
        if self.role == RoleEnum.user and self.rating is not None:
            raise ValueError("User messages cannot have a rating")
        return self 
