from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from uuid import UUID

from app import schemas, database
from app.service.message import MessageService

router = APIRouter(
    prefix="/messages",
    tags=["Messages"]
)

async def get_message_service(db: AsyncSession = Depends(database.get_db)) -> MessageService:
    return MessageService(db)

@router.post("/", response_model=schemas.MessageResponse, status_code=status.HTTP_201_CREATED)
async def create_message(
    message: schemas.MessageCreate, 
    service: MessageService = Depends(get_message_service)
):
    if message.message_id:
        existing = await service.get_by_id(message.message_id)
        if existing:
            raise HTTPException(status_code=409, detail="Message ID already exists")

    return await service.create(message)


@router.get("/", response_model=List[schemas.MessageResponse])
async def read_messages(
    skip: int = 0, 
    limit: int = 100, 
    service: MessageService = Depends(get_message_service)
):
    return await service.get_all(skip=skip, limit=limit)


@router.get("/{message_id}", response_model=schemas.MessageResponse)
async def read_message_detail(
    message_id: UUID, 
    service: MessageService = Depends(get_message_service)
):
    message = await service.get_by_id(message_id)
    if not message:
        raise HTTPException(status_code=404, detail="Message not found")
    return message


@router.put("/{message_id}", response_model=schemas.MessageResponse)
async def update_message(
    message_id: UUID, 
    message_update: schemas.MessageUpdate, 
    service: MessageService = Depends(get_message_service)
):
    updated = await service.update(message_id, message_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Message not found")
    return updated


@router.delete("/{message_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_message(
    message_id: UUID, 
    service: MessageService = Depends(get_message_service)
):
    success = await service.delete(message_id)
    if not success:
        raise HTTPException(status_code=404, detail="Message not found")
    return