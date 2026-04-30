import json
import os
from contextlib import asynccontextmanager
from typing import Dict, List, Optional

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Kendi servislerimiz
from backend.ai_service import AIService
from backend.rag_service import RAGService

try:
    from backend.intent_router import IntentRouter
except ImportError:
    IntentRouter = None
    print("⚠️ UYARI: intent_router.py bulunamadı. Niyet algılama çalışmayacak.")

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

ai_service: Optional[AIService] = None
rag_service: Optional[RAGService] = None
intent_router = None
faq_matcher = None

FAQ_DATA: Dict[str, str] = {}
FAQ_SEMANTIC_THRESHOLD = 0.35     # Benzerlik oranı (düşük = daha benzer)
FAQ_TOP2_MARGIN = 0.05            # Kararsız kalırsa cevap verme
BYPASS_DISTANCE_THRESHOLD = 0.30  # RAG çok eminse direkt cevap ver

class FAQSemanticMatcher:
    def __init__(self, qa_dict: Dict[str, str]):
        self.qa = qa_dict
        model_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "models", "paraphrase-multilingual-MiniLM-L12-v2-clean")
        
        if os.path.exists(model_path):
            print(f"🧠 Semantic Model Yükleniyor: models/{os.path.basename(model_path)}")
            self.embeddings = HuggingFaceEmbeddings(model_name=model_path)
        else:
            print("⚠️ Model bulunamadı! HuggingFace üzerinden varsayılan model deneniyor (Yavaş olabilir)...")
            self.embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

        docs = [Document(page_content=q, metadata={"q": q}) for q in qa_dict.keys()]
        self.vs = FAISS.from_documents(docs, self.embeddings)

    def match_topk(self, user_text: str, k: int = 2):
        if not user_text or not user_text.strip():
            return []
        return self.vs.similarity_search_with_score(user_text, k=k)

@asynccontextmanager
async def lifespan(app: FastAPI):
    global ai_service, rag_service, intent_router, faq_matcher, FAQ_DATA

    print("🚀 Sistem Başlatılıyor...")

    ai_service = AIService()

    rag_service = RAGService()

    try:
        json_path = os.path.join(os.path.dirname(__file__), "..", "data", "sorular.json")
        if os.path.exists(json_path):
            with open(json_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                questions = data.get("questions", []) if isinstance(data, dict) else data
                for item in questions:
                    q = (item.get("question") or item.get("soru") or "").lower().strip()
                    a = (item.get("answer") or item.get("cevap") or "").strip()
                    if q and a:
                        FAQ_DATA[q] = a
            print(f"✅ {len(FAQ_DATA)} adet FAQ sorusu yüklendi.")

            try:
                faq_matcher = FAQSemanticMatcher(FAQ_DATA)
            except Exception as e:
                print(f"❌ Semantic Matcher hatası: {e}")
        else:
            print("⚠️ sorular.json bulunamadı.")
    except Exception as e:
        print(f"❌ JSON Yükleme hatası: {e}")

    if IntentRouter:
        try:
            from backend.intent_router import INTENT_EXAMPLES
            intent_router = IntentRouter(examples_by_intent=INTENT_EXAMPLES)
            print("🧠 Niyet Algılama (Intent Router) Aktif!")
        except Exception as e:
            print(f"⚠️ Intent Router başlatılamadı: {e}")

    yield
    
    print("🛑 Sistem Kapatılıyor...")
    if ai_service:
        await ai_service.close()

app = FastAPI(lifespan=lifespan)

# CORS — tarayıcı tabanlı frontend'den gelen isteklere izin ver
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Production'da kendi domain'inizi yazın
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: List[Message]
    provider: str = "gemini" # 'gemini' veya 'openai'

def _last_user_message(history: List[Dict[str, str]]) -> str:
    for msg in reversed(history):
        if msg.get("role") == "user":
            return msg.get("content") or ""
    return ""

def _replace_last_user(history: List[Dict[str, str]], new_content: str) -> List[Dict[str, str]]:
    enriched = history.copy()
    for i in range(len(enriched) - 1, -1, -1):
        if enriched[i].get("role") == "user":
            enriched[i] = {"role": "user", "content": new_content}
            break
    return enriched

@app.post("/api/chat")
async def chat_endpoint(request: ChatRequest):
    global ai_service, rag_service, intent_router, faq_matcher

    if ai_service is None:
        return {"response": "Sistem henüz hazır değil, lütfen bekleyin.", "source": "error"}

    full_history = [msg.model_dump() for msg in request.messages]
    last_message = _last_user_message(full_history)
    cleaned_input = last_message.lower().strip()

    if intent_router:
        intent_res = intent_router.classify(last_message)
        if intent_res.intent in ["greeting", "thanks", "goodbye"]:
            intent_response = await ai_service.ask_gemini(full_history)
            if intent_response:
                return {"response": intent_response, "source": f"intent/{intent_res.intent}"}
            # Gemini cevap veremediyse normal akışa devam et

    if cleaned_input in FAQ_DATA:
        return {"response": FAQ_DATA[cleaned_input], "source": "faq_exact"}

    if faq_matcher:
        top = faq_matcher.match_topk(last_message, k=1)
        if top:
            doc, score = top[0]
            if score < FAQ_SEMANTIC_THRESHOLD: 
                q_original = doc.metadata["q"]
                return {"response": FAQ_DATA[q_original], "source": "faq_semantic", "score": float(score)}

    context = ""
    if rag_service:
        context = rag_service.get_relevant_context(last_message) 

    if context:
        enriched_prompt = f"""
        Aşağıdaki BAĞLAM bilgisini kullanarak soruyu cevapla.
        
        BAĞLAM:
        {context[:4000]}
        
        SORU:
        {last_message}
        """
    else:
        enriched_prompt = last_message

    enriched_history = _replace_last_user(full_history, enriched_prompt)

    if request.provider == "openai":
        response = await ai_service.ask_openai(enriched_history)
    else:
        response = await ai_service.ask_gemini(enriched_history)
        if not response: 
            response = await ai_service.ask_openai(enriched_history)

    return {"response": response, "source": "llm_rag" if context else "llm_general"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)