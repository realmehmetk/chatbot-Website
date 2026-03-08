from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from backend.ai_service import AIService
import uvicorn

global_ai_service = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global global_ai_service
    print("\n" + "="*50)
    print("⏳ SİSTEM BAŞLATILIYOR...")
    print("🧠 Yapay Zeka Modelleri ve RAG Beyni yükleniyor...")
    print("☕ Bu işlem bilgisayar hızına göre 1-2 dakika sürebilir. Lütfen kapatmayın.")
    print("="*50 + "\n")

    try:
        global_ai_service = AIService()
        print("\n✅ SİSTEM HAZIR! Yapay Zeka devreye girdi.")
    except Exception as e:
        print(f"\n❌ BAŞLATMA HATASI: {e}")
    
    yield

    print("🛑 Sistem kapatılıyor...")
    if global_ai_service:
        await global_ai_service.close()

app = FastAPI(lifespan=lifespan)

class UserRequest(BaseModel):
    message: str

@app.get("/")
def read_root():
    return {"Durum": "EgeChatbot Hazır! 🚀"}

@app.post("/chat/")
async def chat_endpoint(request: UserRequest):
    if not request.message:
        raise HTTPException(status_code=400, detail="Mesaj boş olamaz.")
    
    if global_ai_service is None:
         raise HTTPException(status_code=503, detail="Sistem henüz hazır değil, lütfen bekleyin.")

    try:
        response = await global_ai_service.get_response(request.message)
        return {"response": response}
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)