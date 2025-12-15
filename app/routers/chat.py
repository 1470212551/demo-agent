from fastapi import APIRouter, Depends
from app.schemas.chat import ChatRequest
from app.services.chat_service import ChatService
from app.database.session import get_async_db

router = APIRouter()

@router.post("/chat-messages-myops")
async def chat(
    request: ChatRequest,
    db=Depends(get_async_db)
):
    service = ChatService(db)
    return await service.handle(request)
