
from embedding import QwenEmbedding


def main():
    model = QwenEmbedding()

    print("=" * 50)
    print("Qwen3 Embedding 0.6B")
    print("=" * 50)

    while True:
        text = input("\nEnter text: ").strip()

        if text.lower() == "exit":
            break

        if not text:
            continue

        try:
            vector = model.embed_text(text)

            print("\nEmbedding generated successfully!")
            print("Dimensions:", len(vector))
            print("First 10 values:", vector[:10])

        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
