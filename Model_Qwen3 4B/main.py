
import ollama

MODEL_NAME = "qwen3:4b-q4_K_M"

messages = [
    {
        "role": "system",
        "content": (
            "You are an AI assistant specializing in MLOps, "
            "machine learning, MLflow, Kubernetes, Docker, "
            "CI/CD, and infrastructure. Explain concepts "
            "clearly and provide accurate answers."
        )
    }
]

print("=" * 50)
print("Qwen3 4B - MLOps AI Assistant")
print("Type 'exit' to stop or 'clear' to reset.")
print("=" * 50)

while True:
    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    if user_input.lower() == "clear":
        messages = messages[:1]
        print("Conversation cleared.")
        continue

    if not user_input:
        continue

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=messages,
            think=False,
            stream=True
        )

        print("\nAI: ", end="", flush=True)

        full_response = ""

        for chunk in response:
            content = chunk.message.content or ""
            print(content, end="", flush=True)
            full_response += content

        messages.append({
            "role": "assistant",
            "content": full_response
        })

        print()

    except Exception as e:
        messages.pop()
        print(f"\nError: {e}")
