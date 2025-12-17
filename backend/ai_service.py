import httpx
from utils import get_next_gemini_key, get_next_openai_key, get_gemini_count, get_openai_count

class AIService:
    def __init__(self):
        self.client = httpx.AsyncClient(timeout=20)

    async def ask_openai(self, full_history: str):
        url = "https://api.openai.com/v1/chat/completions"
        max_retries = get_openai_count()

        if max_retries == 0:
            raise ValueError("OpenAI_API_Key environment variable is not set or empty.")

        for attempt in range(max_retries):
            try:
                api_key = get_next_openai_key()

                headers = {
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json"
                }

                payload = {
                    "model": "gpt-4o-mini",
                    "messages": full_history,
                    "max_tokens": 500,      
                    "temperature": 0.7
                }
                response = await self.client.post(url, headers=headers, json=payload)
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
        for msg in full_history:
            role = "model" if msg["role"] == "assistant" else "user"
            if msg["role"] == "system":
                role = "user"

            gemini_contents.append({
                "role": role,
                "parts": [{"text": msg["content"]}]
            })

        for attempt in range(max_retries):
            try:
                api_key = get_next_gemini_key()
                url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"
                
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

            except Exception as e:
                print(f"HATA (Gemini - Deneme {attempt+1}): {e}")
                if attempt == max_retries - 1:
                    return f"Gemini Hata: {str(e)}"
        
    async def close(self):
        await self.client.aclose()

ai_service = AIService()