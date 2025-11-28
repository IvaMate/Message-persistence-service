from fastapi import FastAPI, Depends
from contextlib import asynccontextmanager

from app import database, security
from app.models import message
from app.routers import messages

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with database.engine.begin() as conn:
        await conn.run_sync(message.Base.metadata.create_all)
    yield



app = FastAPI(
    title="My message API",
    version="1.0.0",
    lifespan=lifespan,
    dependencies=[Depends(security.get_api_key)],
    openapi_tags=[
        {"name": "Messages", "description": "Operations handling chat messages archiving."}
    ],
)

app.include_router(messages.router)