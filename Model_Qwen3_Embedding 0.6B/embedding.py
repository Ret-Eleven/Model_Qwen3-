
from ollama import Client

MODEL_NAME = "qwen3-embedding:0.6b"

client = Client(host="http://localhost:11434")


class QwenEmbedding:

    def __init__(self):
        self.model = MODEL_NAME

    def embed_text(self, text: str):
        response = client.embed(
            model=self.model,
            input=text
        )

        return response.embeddings[0]

    def embed_documents(self, documents: list[str]):
        response = client.embed(
            model=self.model,
            input=documents
        )

        return response.embeddings

    def embed_query(self, query: str):
        instruction = (
            "Given a user question, retrieve relevant "
            "documents that answer the question."
        )

        text = f"Instruct: {instruction}\nQuery: {query}"

        return self.embed_text(text)
