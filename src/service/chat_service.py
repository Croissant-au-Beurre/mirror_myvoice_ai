# import anthropic
import requests


class ChatService:
    # def __init__(self):
    #     # 3. Claude APIで返答生成
    #     self.client = anthropic.Anthropic(api_key="YOUR_API_KEY")
    #     self.history = []

    # def chat(self, user_text):
    #     self.history.append({"role": "user", "content": user_text})
    #     response = self.client.messages.create(
    #         model="claude-sonnet-4-5",
    #         max_tokens=1024,
    #         system="あなたは親切な日本語のアシスタントです。",
    #         messages=self.history
    #     )
    #     reply = response.content[0].text
    #     self.history.append({"role": "assistant", "content": reply})
    #     return reply

    def chat(self, text):
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3:8b",
                "prompt": text,
                "stream": False
            }
        )

        result = response.json()
        return result["response"]