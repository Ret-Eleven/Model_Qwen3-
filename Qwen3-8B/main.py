
from chatbot import QwenChatbot


def main():
    chatbot = QwenChatbot()

    print("=" * 50)
    print("Qwen3 8B - AI Chatbot")
    print("Type 'exit' to quit or 'clear' to reset.")
    print("=" * 50)

    while True:
        prompt = input("\nYou: ").strip()

        if prompt.lower() == "exit":
            break

        if prompt.lower() == "clear":
            chatbot.reset()
            print("Conversation cleared.")
            continue

        if not prompt:
            continue

        try:
            answer = chatbot.chat(prompt)
            print(f"\nQwen3: {answer}")

        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
