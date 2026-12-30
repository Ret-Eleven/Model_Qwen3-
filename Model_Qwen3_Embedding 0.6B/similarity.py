
import numpy as np
from embedding import QwenEmbedding


class DocumentSearch:

    def __init__(self, documents):
        self.model = QwenEmbedding()
        self.documents = documents

        self.vectors = np.array(
            self.model.embed_documents(documents)
        )

    def cosine_similarity(self, vector_a, vector_b):
        denominator = (
            np.linalg.norm(vector_a)
            * np.linalg.norm(vector_b)
        )

        if denominator == 0:
            return 0.0

        return np.dot(vector_a, vector_b) / denominator

    def search(self, query, top_k=3):
        query_vector = np.array(
            self.model.embed_query(query)
        )

        scores = [
            self.cosine_similarity(query_vector, vector)
            for vector in self.vectors
        ]

        ranked_indices = np.argsort(scores)[::-1][:top_k]

        return [
            {
                "document": self.documents[i],
                "score": float(scores[i])
            }
            for i in ranked_indices
        ]


if __name__ == "__main__":

    documents = [
        "MLflow is used for tracking ML experiments.",
        "Kubernetes manages containerized applications.",
        "Docker packages applications into containers.",
        "Grafana monitors system performance.",
        "PostgreSQL is a relational database.",
        "GitHub Actions automates CI/CD pipelines."
    ]

    search_engine = DocumentSearch(documents)

    query = input("Enter your question: ")

    results = search_engine.search(query)

    for result in results:
        print("\nDocument:", result["document"])
        print("Score:", round(result["score"], 4))
