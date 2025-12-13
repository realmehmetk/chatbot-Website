from dotenv import load_dotenv
from backend.memory import MemoryManager
from backend.ai_service import AIService

def main():
    load_dotenv()

    ai = AIService()
    memory_manager = MemoryManager()

    rows = memory_manager.get_all_conversations()
    print("DB'den gelen kayıt sayısı:", len(rows))
    for row in rows[:5]:
        print(row)

    print("EgeChatbot: Merhaba! Sohbete başlayabilirsin. Çıkmak için 'çık', 'exit' veya 'quit' yaz.")

    while True:
        user_input = input("Kullanıcı: ")

        if user_input.lower() in ["çık", "exit", "quit"]:
            print("EgeChatbot: Hoşçakal! 😊")
            break

        cevap = ai.get_reply(user_input)
        print("EgeChatbot:", cevap)

        memory_manager.save_conversation(
            model="gpt-4.1-mini",
            user_input=user_input,
            chatbot_response= cevap
        )

if __name__ == "__main__":
    main()