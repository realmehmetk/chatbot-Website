from openai import OpenAI
import os

class AIService:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.history = [{"role": "system", "content": "You are a helpful assistant."}]


    def get_reply(self, user_input: str) -> str:
        self.history.append({"role": "user", "content": user_input})
        
        response = self.client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=self.history,
        )

        chatbot_response = response.choices[0].message.content

        self.history.append({"role": "assistant", "content": chatbot_response})

        return chatbot_response

