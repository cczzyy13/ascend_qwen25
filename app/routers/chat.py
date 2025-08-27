from fastapi import APIRouter, Depends
from pydantic import BaseModel
from app.clients.mindie_client import MindIEClient

router = APIRouter()

class ChatRequest(BaseModel):
    prompt: str

class ChatResponse(BaseModel):
    response: str

@router.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest, client: MindIEClient = Depends(MindIEClient)) -> ChatResponse:
    """Generate text from a prompt using the MindIE backend."""
    text = await client.generate(req.prompt)
    return ChatResponse(response=text)
