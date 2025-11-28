import pytest
from pydantic import ValidationError
from datetime import datetime, timedelta, timezone
from uuid import uuid4
from app.schemas import MessageCreate, RoleEnum

def test_valid_message_create():
    """Test creating a valid message object."""
    data = MessageCreate(
        chat_id=uuid4(),
        content="Hello world",
        sent_at=datetime.now(timezone.utc),
        role=RoleEnum.user
    )
    assert data.content == "Hello world"

def test_profanity_filter():
    """Test that forbidden words raise a ValueError."""
    with pytest.raises(ValidationError) as exc:
        MessageCreate(
            chat_id=uuid4(),
            content="This is a spam message",
            sent_at=datetime.now(timezone.utc),
            role=RoleEnum.user
        )
    assert "Message contains forbidden words" in str(exc.value)

def test_future_date_filter():
    """Test that future dates raise a ValueError."""
    future = datetime.now(timezone.utc) + timedelta(days=1)
    with pytest.raises(ValidationError) as exc:
        MessageCreate(
            chat_id=uuid4(),
            content="Hello",
            sent_at=future,
            role=RoleEnum.user
        )
    assert "Cannot archive messages from the future" in str(exc.value)

def test_user_cannot_have_rating():
    """Test the logic that Users cannot have a rating."""
    with pytest.raises(ValidationError) as exc:
        MessageCreate(
            chat_id=uuid4(),
            content="Hello",
            sent_at=datetime.now(timezone.utc),
            role=RoleEnum.user,
            rating=True
        )
    assert "User messages cannot have a rating" in str(exc.value)

def test_ai_can_have_rating():
    """Test that AI role accepts a rating."""
    msg = MessageCreate(
        chat_id=uuid4(),
        content="Hello",
        sent_at=datetime.now(timezone.utc),
        role=RoleEnum.ai,
        rating=True
    )
    assert msg.rating is True
