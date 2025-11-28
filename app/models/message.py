import uuid
from datetime import datetime
from sqlalchemy import String, Boolean, DateTime, UUID, Enum
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base
import enum

class RoleEnum(str, enum.Enum):
    ai = "ai"
    user = "user"

class Message(Base):
    __tablename__ = "messages"

    message_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    chat_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), index=True)
    content: Mapped[str] = mapped_column(String)
    rating: Mapped[bool | None] = mapped_column(Boolean, nullable=True)
    sent_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    role: Mapped[RoleEnum] = mapped_column(Enum(RoleEnum))

