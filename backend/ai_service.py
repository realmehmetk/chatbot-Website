import os
import asyncio
import httpx
import google.generativeai as genai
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
        self.client = httpx.AsyncClient(timeout=20)

    async def ask_openai(self, full_history: str):
        url = "https://api.openai.com/v1/chat/completions"
        max_retries = get_openai_count()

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
                print(f"HATA (OpenAI): Bu anahtar çalışmadı ({str(e)}). Sıradakine geçiliyor...")
                if attempt == max_retries - 1:
                    return f"Bütün anahtarlar denendi ama cevap alınamadı. Son hata: {str(e)}"
                        
    async def ask_gemini(self, full_history: list):
        max_retries = get_gemini_count()
        if max_retries == 0:
            raise ValueError("Gemini_API_Key environment variable is not set or empty.")
        
        gemini_contents = []
        for msg in history:
            role = "model" if msg["role"] == "assistant" else "user"
            gemini_contents.append({
                "role": role,
                "parts": [msg["content"]]
            })

        for _ in range(len(GEMINI_KEYS)):
            try:
                api_key = get_next_gemini_key().strip()
                url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent?key={api_key}"
                
                payload = {
                    "contents": gemini_contents,
                    "generationConfig": {"maxOutputTokens": 500}
                }
                
                headers = {"Content-Type": "application/json"}

                response = await self.client.post(url, headers=headers, json=payload)
                response.raise_for_status()
                
                data = response.json()
                
                if "candidates" in data and data["candidates"]:
                    return data["candidates"][0]["content"]["parts"][0]["text"]
                else:
                    print("Gemini boş cevap döndü, diğer anahtara geçiliyor...")
                    continue

                response = await model.generate_content_async(gemini_contents)
                return response.text
            except Exception as e:
                print(f"HATA (Gemini - Deneme {attempt+1}): {e}")
                if attempt == max_retries - 1:
                    raise e
        
        if context:
            print(f"📄 Bulunan Bağlam: {context[:50]}...")
            enriched_prompt = f"""
            Aşağıdaki BAĞLAM bilgisini referans alarak kullanıcının sorusunu cevapla.
            
            BAĞLAM:
            {context}
            
            KULLANICI SORUSU:
            {user_input}
            """
        else:
            enriched_prompt = user_input

        temp_history = self.full_history + [{"role": "user", "content": enriched_prompt}]

        response = await self.ask_gemini(temp_history)

        if not response:
            print("⚠️ Gemini cevap veremedi, OpenAI devreye giriyor...")
            response = await self.ask_openai(temp_history)

        if response:
            self.full_history.append({"role": "user", "content": user_input})
            self.full_history.append({"role": "assistant", "content": response})
            return response
        else:
            return "Üzgünüm, şu an servisler cevap veremiyor."
    async def close(self):
        await self.http_client.aclose()