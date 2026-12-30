
from ollama import Client

MODEL_NAME = "qwen3:8b-q4_K_M"

client = Client(host="http://localhost:11434")


class QwenChatbot:
    def __init__(self):
        self.messages = [
            {
                "role": "system",
                "content": (
                    "You are a helpful AI assistant specializing "
                    "in MLOps, MLflow, Kubernetes, Docker, "
                    "CI/CD and machine learning."
                )
            }
        ]

    def chat(self, prompt):
        messages = self.messages + [
            {"role": "user", "content": prompt}
        ]

        response = client.chat(
            model=MODEL_NAME,
            messages=messages,
            think=False,
            options={
                "temperature": 0.6,
                "top_p": 0.95,
                "top_k": 20,
                "num_ctx": 4096,
                "num_predict": 2048
            }
        )

        answer = response.message.content

        self.messages = messages + [
            {"role": "assistant", "content": answer}
        ]

        return answer

    def reset(self):
        self.messages = self.messages[:1]
