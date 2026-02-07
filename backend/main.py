import json
import os
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict
from contextlib import asynccontextmanager
from ai_service import ai_service

FAQ_DATA = {}

def load_faq_data():
    global FAQ_DATA
    try:    
        file_path = os.path.join(os.path.dirname(__file__), "sorular.json")
        
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            if "questions" in data:
                for item in data["questions"]:
                    question_text = item["question"].lower().strip()
                    answer_text = item["answer"]
                    FAQ_DATA[question_text] = answer_text
                
                print(f"✅ {len(FAQ_DATA)} adet soru veritabanından yüklendi.")
            else:
                print("⚠️ JSON formatı beklendiği gibi değil ('questions' anahtarı yok).")
        else:
            print("⚠️ sorular.json dosyası bulunamadı, sadece AI çalışacak.")
            FAQ_DATA = {}

    except Exception as e:
        print(f"❌ JSON yüklenirken hata oluştu: {e}")

@asynccontextmanager
async def lifespan(app: FastAPI):
    load_faq_data()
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

    last_user_message = ""
    for msg in reversed(full_history):
        if msg["role"] == "user":
            last_user_message = msg["content"]
            break

    cleaned_input = last_user_message.lower().strip()

    if cleaned_input in FAQ_DATA:
        print(f"🎯 Veritabanında bulundu: '{cleaned_input}'")
        return {
            "response": FAQ_DATA[cleaned_input],
            "provider": "local_db"
        }

    selected_provider = request.provider.lower()
    response_text = ""
    final_provider = selected_provider

    if selected_provider == "openai":
        try:
            response_text = await ai_service.ask_openai(full_history)
            final_provider = "openai"
        except Exception as e:
            response_text = f"OpenAI hata verdi: {str(e)}"
            final_provider = "failed"
            
    else:
        try:
            response_text = await ai_service.ask_gemini(full_history)
            final_provider = "gemini"
        
        except Exception as e:
            print(f"⚠️ Gemini başarısız oldu ({str(e)}). OpenAI'ye geçiliyor...")
            try:
                response_text = await ai_service.ask_openai(full_history)
                final_provider = "openai"
            except Exception as e2:
                response_text = "Üzgünüm, şu an ne yerel veritabanında ne de yapay zekada cevap bulabildim."
                final_provider = "failed"
    
    return {
        "response": response_text,
        "provider": final_provider
    }

@app.get("/api/health")
async def root():
    return {"status": "OK", "loaded_questions": len(FAQ_DATA)}