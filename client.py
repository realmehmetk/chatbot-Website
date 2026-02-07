import requests
import sys

API_URL = "http://127.0.0.1:8000/chat/"

def main():
    print("--- EgeChatbot Müşteri Paneli (Client) ---")
    print("Çıkmak için 'exit' veya 'çık' yazabilirsin.\n")
    print("NOT: Backend sunucusunun (uvicorn) açık olduğundan emin ol!\n")

    while True:
        try:
            user_input = input("👤 Sen: ").strip()
            
            if user_input.lower() in ["exit", "çık", "q"]:
                print("👋 Kendine iyi bak. Görüşmek üzere!")
                break
            
            if not user_input:
                continue

            print("🤖 Bot yazıyor...", end="\r")

            payload = {
                "message": user_input
            }

            response = requests.post(API_URL, json=payload)

            if response.status_code == 200:
                data = response.json()

                bot_reply = data.get("response", "Cevap yok")

                print(" " * 20, end="\r")
                print(f"🤖 Bot: {bot_reply}")

            else:
                print(f"\n❌ HATA: Sunucu {response.status_code} döndü.")
                print("Detay:", response.text)

        except requests.exceptions.ConnectionError:
            print("\n❌ HATA: Backend sunucusuna ulaşılamadı!")
            print("👉 Çözüm: Başka bir terminalde 'uvicorn main:app --reload' çalıştır.")
            break
        except Exception as e:
            print(f"\n❌ Beklenmedik hata: {e}")
            break

if __name__ == "__main__":
    main()