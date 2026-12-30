
from ollama import Client
from similarity import DocumentSearch

client = Client(host="http://localhost:11434")

LLM_MODEL = "qwen3:8b-q4_K_M"

documents = [
    "MLflow tracks machine learning experiments and models.",
    "Kubernetes manages container deployment and scaling.",
    "Docker packages applications into portable containers.",
    "Grafana visualizes infrastructure monitoring metrics.",
    "PostgreSQL stores structured application data.",
    "GitHub Actions automates CI/CD workflows."
]

search_engine = DocumentSearch(documents)


def rag_chat(question):

    results = search_engine.search(
        question,
        top_k=3
    )

    context = "\n".join(
        result["document"]
        for result in results
    )

    prompt = f"""
    Answer the question using the provided context.

    Context:
    {context}

    Question:
    {question}

    If the context does not contain enough information,
    say that you do not have enough information.
    """

    response = client.chat(
        model=LLM_MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are an MLOps assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        think=False,
        options={
            "temperature": 0.2,
            "num_ctx": 4096
        }
    )

    return response.message.content


if __name__ == "__main__":

    print("MLOps RAG Chatbot")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        try:
            answer = rag_chat(question)
            print("\nAssistant:", answer)

        except Exception as error:
            print("Error:", error)
