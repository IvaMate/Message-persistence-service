from uuid import UUID
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app import schemas
from app.models import message

class MessageService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, payload: schemas.MessageCreate) -> message.Message:
        db_message = message.Message(**payload.model_dump())
        
        self.db.add(db_message)
        await self.db.commit()
        await self.db.refresh(db_message)
        return db_message

    async def get_all(self, skip: int = 0, limit: int = 100) -> List[message.Message]:
        query = select(message.Message).offset(skip).limit(limit)
        result = await self.db.execute(query)
        return result.scalars().all()

    async def get_by_id(self, message_id: UUID) -> Optional[message.Message]:
        query = select(message.Message).where(message.Message.message_id == message_id)
        result = await self.db.execute(query)
        return result.scalar_one_or_none()

    async def update(self, message_id: UUID, payload: schemas.MessageUpdate) -> Optional[message.Message]:
        db_message = await self.get_by_id(message_id)
        if not db_message:
            return None
        
        update_data = payload.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_message, key, value)
            
        await self.db.commit()
        await self.db.refresh(db_message)
        return db_message

    async def delete(self, message_id: UUID) -> bool:
        db_message = await self.get_by_id(message_id)
        if not db_message:
            return False
            
        await self.db.delete(db_message)
        await self.db.commit()
        return True
