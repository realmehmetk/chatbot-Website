import requests
import sys

API_URL = "http://127.0.0.1:8000/api/chat"

def main():
    chat_history = [
        {"role": "system", "content": "Sen yardımsever, samimi ve kısa cevaplar veren bir asistansın."}
    ]

    print("--- EgeChatbot Terminale Hoşgeldin! ---")
    print("Çıkmak için 'exit' veya 'çık' yazabilirsin.\n")

    while True:
        try:
            user_input = input("Sen: ")
            if user_input.lower() in ["exit", "çık"]:
                print("Kendine iyi bak. Görüşmek üzere! 👋")
                break

            chat_history.append({"role": "user", "content": user_input})

            payload = {
                "messages": chat_history,
                "provider": "gemini"
            }

            print("Bot yazıyor...", end="\r")

            response = requests.post(API_URL, json=payload)

            if response.status_code == 200:
                data = response.json()

                bot_reply = data["response"]
                provider_used = data["provider"]

                print(f"Bot ({provider_used}): {bot_reply}")

                chat_history.append({"role": "assistant", "content": bot_reply})
            else:
                print(f"\n HATA: Sunucu {response.status_code} hatası döndü.")
                print("Detay:", response.text)

        except requests.exceptions.ConnectionError:
            print("\n HATA: Backend sunucusuna ulaşılamadı!")
            print("Lütfen önce 'backend' klasörüne gidip 'uvicorn main:app' komutunu çalıştır.")
            break
        except Exception as e:
            print(f"\nBeklenmedik bir hata oluştu: {e}")
            break

if __name__ == "__main__":
    main()  