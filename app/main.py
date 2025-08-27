from fastapi import FastAPI
from app.routers import health, chat

app = FastAPI(title="Qwen2-72B on Ascend via MindIE", version="0.1.0")
app.include_router(health.router, tags=["health"])
app.include_router(chat.router, tags=["chat"])

