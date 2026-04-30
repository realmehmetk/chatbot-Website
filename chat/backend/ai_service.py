import os
import httpx
from google import genai
from google.genai import types
from dotenv import load_dotenv
from backend.data_handler import DataHandler
from backend.rag_service import RAGService
from backend.SystemPrompt import System_Instruction

load_dotenv()

GEMINI_KEYS = os.getenv("GEMINI_API_KEYS", "").split(",")
if not GEMINI_KEYS or GEMINI_KEYS == ['']:
    single_key = os.getenv("GEMINI_API_KEY")
    GEMINI_KEYS = [single_key] if single_key else []

OPENAI_KEYS = os.getenv("OPENAI_API_KEYS", "").split(",")
if not OPENAI_KEYS or OPENAI_KEYS == ['']:
    single_key = os.getenv("OPENAI_API_KEY")
    OPENAI_KEYS = [single_key] if single_key else []

current_gemini_index = 0
current_openai_index = 0

def get_gemini_key():
    global current_gemini_index
    if not GEMINI_KEYS: return None
    key = GEMINI_KEYS[current_gemini_index]
    current_gemini_index = (current_gemini_index + 1) % len(GEMINI_KEYS)
    return key.strip()

def get_openai_key():
    global current_openai_index
    if not OPENAI_KEYS: return None
    key = OPENAI_KEYS[current_openai_index]
    current_openai_index = (current_openai_index + 1) % len(OPENAI_KEYS)
    return key.strip()

class AIService:
    def __init__(self):
        self.data_handler = DataHandler()
        self.rag = RAGService()
        self.http_client = httpx.AsyncClient(timeout=30) 

    async def ask_openai(self, history):
        if not OPENAI_KEYS:
            return None

        print("🤖 OpenAI Modeli deneniyor...")
        for _ in range(len(OPENAI_KEYS)): 
            try:
                api_key = get_openai_key()
                url = "https://api.openai.com/v1/chat/completions"
                headers = {
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json"
                }

                messages_payload = [{"role": "system", "content": System_Instruction}] + history
                
                payload = {
                    "model": "gpt-4o-mini", 
                    "messages": messages_payload,
                    "max_tokens": 500,
                    "temperature": 0.7
                }
                
                response = await self.http_client.post(url, headers=headers, json=payload)
                response.raise_for_status()
                data = response.json()
                return data['choices'][0]['message']['content']
            
            except Exception as e:
                print(f"❌ OpenAI Hatası: {e}")
                continue 
        return None

    async def ask_gemini(self, history):
        if not GEMINI_KEYS:
            return None

        print("✨ Gemini Modeli deneniyor...")

        # Geçmişi Gemini formatına çevir
        gemini_contents = []
        for msg in history:
            role = "model" if msg["role"] == "assistant" else "user"
            gemini_contents.append(
                types.Content(
                    role=role,
                    parts=[types.Part.from_text(text=msg["content"])]
                )
            )

        for _ in range(len(GEMINI_KEYS)):
            try:
                api_key = get_gemini_key()
                client = genai.Client(api_key=api_key)
                
                response = await client.aio.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=gemini_contents,
                    config=types.GenerateContentConfig(
                        system_instruction=System_Instruction,
                        max_output_tokens=500,
                        temperature=0.7,
                    )
                )
                return response.text
            except Exception as e:
                print(f"❌ Gemini Hatası: {e}")
                continue
        return None

    async def get_response(self, messages: list[dict[str, str]]):
        if not messages:
            return "Mesaj geçmişi boş."
        
        last_user_message = messages[-1]["content"]
        print(f"📥 Yeni Soru: {last_user_message}")

        json_answer = self.data_handler.find_answer(last_user_message)
        if json_answer and json_answer != "Cevap yok":
            print(f"🎯 JSON Cevabı bulundu: {json_answer}")
            return json_answer

        print("🔍 Bilgi bankası taranıyor (RAG)...")
        context = self.rag.get_relevant_context(last_user_message)

        enriched_prompt = last_user_message
        if context:
            print(f"📄 Bulunan Bağlam: {context[:50]}...")
            enriched_prompt = f"""
            Aşağıdaki BAĞLAM bilgisini referans alarak kullanıcının sorusunu cevapla.
            
            BAĞLAM:
            {context}
            
            KULLANICI SORUSU:
            {last_user_message}
            """

        current_history: list[dict[str, str]] = list(messages)
        current_history[-1] = {"role": "user", "content": enriched_prompt}

        response = await self.ask_gemini(current_history)

        if not response:
            print("⚠️ Gemini cevap veremedi, OpenAI devreye giriyor...")
            response = await self.ask_openai(current_history)

        if response:
            return response
        else:
            return "Üzgünüm, şu an servisler cevap veremiyor."

    async def close(self):
        await self.http_client.aclose()