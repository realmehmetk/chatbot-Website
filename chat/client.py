import requests
import json
import sys

# Sunucu Adresi (Backend çalışıyor olmalı)
API_URL = "http://127.0.0.1:8000/api/chat"

# Renkli Çıktılar için (Windows'ta çalışmazsa düz yazı görünür)
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def main():
    # Sohbet Geçmişi (Her açılışta sıfırlanır)
    history = []

    print(f"{Colors.HEADER}--- EGE AI CHATBOT ---{Colors.ENDC}")
    print(f"{Colors.WARNING}Çıkmak için 'q, quit, exit, çıkış', Hafızayı temizlemek için 'clear' yaz.{Colors.ENDC}\n")

    while True:
        try:
            # 1. Kullanıcıdan Girdi Al
            user_input = input(f"{Colors.GREEN}Sen: {Colors.ENDC}").strip()

            # Boşsa geç
            if not user_input:
                continue

            # Çıkış Komutu
            if user_input.lower() in ['q', 'quit', 'exit', 'çıkış']:
                print(f"{Colors.WARNING}Görüşürüz! 👋{Colors.ENDC}")
                break

            # Temizleme Komutu
            if user_input.lower() == 'clear':
                history = []
                print(f"{Colors.WARNING}🧹 Hafıza temizlendi!{Colors.ENDC}")
                continue

            # 2. Mesajı Geçmişe Ekle
            history.append({"role": "user", "content": user_input})

            # 3. Sunucuya Gönder (Payload)
            payload = {
                "messages": history,
                "provider": "gemini"  # İstersen 'openai' yapabilirsin
            }

            try:
                # POST İsteği At
                response = requests.post(API_URL, json=payload, timeout=120)
                response.raise_for_status() # Hata varsa yakala

                data = response.json()
                bot_response = data.get("response", "Hata: Cevap yok.")
                source = data.get("source", "unknown") # Cevap nereden geldi? (RAG, FAQ, LLM)

                # 4. Bot Cevabını Ekrana Bas
                print(f"{Colors.CYAN}Bot ({source}): {Colors.ENDC}{bot_response}")

                # 5. Bot Cevabını Geçmişe Ekle (Hafıza Güçlensin)
                history.append({"role": "assistant", "content": bot_response})

            except requests.exceptions.ConnectionError:
                print(f"{Colors.FAIL}HATA: Sunucuya bağlanılamadı! (Backend çalışıyor mu?){Colors.ENDC}")
                # Hata alınca son eklenen kullanıcı mesajını sil ki hafıza bozulmasın
                history.pop()
            
            except Exception as e:
                print(f"{Colors.FAIL}HATA: {e}{Colors.ENDC}")
                history.pop()

        except KeyboardInterrupt:
            print("\nÇıkış yapılıyor...")
            break

if __name__ == "__main__":
    main()