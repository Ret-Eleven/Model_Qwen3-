# Qwen3 Embedding 0.6B

Generate text embeddings locally with Ollama, search documents by meaning, or use the most relevant documents to answer a question. The embedding model turns text into numerical vectors. Only the optional retrieval-augmented generation (RAG) chatbot needs a second model to write answers.

## Quick start on Windows

Install Python 3.11 or newer and [Ollama](https://ollama.com/download/windows). Start Ollama and open PowerShell in the folder containing this README.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
ollama pull qwen3-embedding:0.6b
.\.venv\Scripts\python.exe main.py
```

Enter `MLflow tracks experiments.` at the prompt. You should see the vector's dimensions and first 10 values. Type `exit` to quit.

All examples use the virtual environment directly. The Python client connects to Ollama at `http://localhost:11434`.

## Search documents by meaning

```powershell
.\.venv\Scripts\python.exe similarity.py
```

Try asking `Which tool helps me track model experiments?` The script ranks six sample documents by cosine similarity and prints the three closest matches with their scores. Higher scores indicate closer matches.

To search your own text, edit the `documents` list in [similarity.py](similarity.py) and rerun the script. It builds the index in memory at startup. [embedding.py](embedding.py) adds a retrieval instruction to search queries and embeds documents as written.

## Ask questions with the RAG chatbot

Download the additional chat model once, then start the chatbot.

```powershell
ollama pull qwen3:8b-q4_K_M
.\.venv\Scripts\python.exe rag.py
```

Try `What does Grafana visualize?` The chatbot retrieves three documents and asks Qwen3 8B to answer using that context. Each question is independent. Type `exit` to quit.

The chatbot has its own `documents` list in [rag.py](rag.py). Edit that list to change the chatbot's knowledge base.

## Serve embeddings over HTTP

```powershell
.\.venv\Scripts\python.exe -m uvicorn api:app --host 127.0.0.1 --port 8000
```

Open [Swagger UI](http://127.0.0.1:8000/docs) or run the examples below in a second PowerShell window. Press **Ctrl+C** in the server terminal to stop it.

| Endpoint | Input | Response fields |
| --- | --- | --- |
| `GET /` | No body | `model`, `status` |
| `POST /embed` | A nonempty `text` string | `model`, `dimensions`, `embedding` |
| `POST /embed/batch` | A `documents` array containing at least one string | `model`, `total_documents`, `dimensions`, `embeddings` |

### Embed one text

```powershell
$body = @{ text = 'MLflow tracks experiments.' } | ConvertTo-Json
$result = Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:8000/embed' -ContentType 'application/json' -Body $body
$result.dimensions
$result.embedding[0..9]
```

### Embed multiple documents

```powershell
$body = @{ documents = @('Docker packages applications.', 'Grafana visualizes metrics.') } | ConvertTo-Json
$batch = Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:8000/embed/batch' -ContentType 'application/json' -Body $body
$batch.total_documents
$batch.embeddings[0].Count
```

The first value should be `2`. The second should match `$batch.dimensions`.

## Troubleshooting

- **Connection refused** — Start Ollama or run `ollama serve` in a separate terminal if the service is stopped.
- **HTTP 503** — Run `ollama list` and verify that `qwen3-embedding:0.6b` is installed. Try the same text in `main.py` to see the underlying error. A successful `GET /` only confirms that FastAPI is running.
- **HTTP 422** — Check the JSON field names and input types against the endpoint table. Empty text and an empty document array fail validation.
