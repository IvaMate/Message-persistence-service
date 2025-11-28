from pydantic import ConfigDict
from uuid import UUID
from .base import MessageBase

class MessageResponse(MessageBase):
    message_id: UUID

    model_config = ConfigDict(from_attributes=True)
