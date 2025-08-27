from fastapi import APIRouter, Depends
from app.clients.mindie_client import MindIEClient

router = APIRouter()

@router.get("/health")
async def health(client: MindIEClient = Depends(MindIEClient)) -> dict:
    """Simple health endpoint checking MindIE backend readiness."""
    ready = await client.ready()
    return {"status": "ok" if ready else "unavailable"}
