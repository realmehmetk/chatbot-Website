from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict
from contextlib import asynccontextmanager
from ai_service import ai_service

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await ai_service.close()
    print("AI Service closed.")

app = FastAPI(lifespan=lifespan)

class ChatRequest(BaseModel):
    messages: List[Dict[str, str]]
    provider: str = "gemini"

@app.post("/api/chat")
async def chat_endpoint(request: ChatRequest):
    full_history = request.messages
    selected_provider = request.provider.lower()

    response_text = ""
    final_provider = selected_provider

    if selected_provider == "openai":
        response_text = await ai_service.ask_openai(full_history)
        final_provider = "openai"
    else:
        response_text = await ai_service.ask_gemini(full_history)
        is_failed = "Hata" in response_text or "anahtarlar denendi" in response_text or "yok" in response_text

        if is_failed:
            print("Gemini başarısız oldu, OpenAI'ye geçiliyor...")
            response_text = await ai_service.ask_openai(full_history)
            final_provider = "openai"
        else:
            final_provider = "gemini"
    
    return{
        "response": response_text,
        "provider": final_provider
    }

@app.get("/api/health")
async def root():
    return {"status": "OK", "info": "Backend hazır. Hafıza tutmuyor, client göndermeli."}