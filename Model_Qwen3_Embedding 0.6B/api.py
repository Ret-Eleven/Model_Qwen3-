
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from embedding import QwenEmbedding

app = FastAPI(
    title="Qwen3 Embedding API",
    description="Text embedding and vector generation",
    version="1.0.0"
)

model = QwenEmbedding()


class EmbeddingRequest(BaseModel):
    text: str = Field(min_length=1)


class BatchEmbeddingRequest(BaseModel):
    documents: list[str] = Field(min_length=1)


@app.get("/")
def home():
    return {
        "model": "qwen3-embedding:0.6b",
        "status": "API running"
    }


@app.post("/embed")
def generate_embedding(request: EmbeddingRequest):
    try:
        vector = model.embed_text(request.text)

        return {
            "model": model.model,
            "dimensions": len(vector),
            "embedding": vector
        }

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail="Embedding generation failed"
        ) from error


@app.post("/embed/batch")
def generate_batch(request: BatchEmbeddingRequest):
    try:
        vectors = model.embed_documents(
            request.documents
        )

        return {
            "model": model.model,
            "total_documents": len(vectors),
            "dimensions": len(vectors[0]),
            "embeddings": vectors
        }

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail="Batch embedding failed"
        ) from error
