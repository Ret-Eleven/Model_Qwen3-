# Local Qwen3 examples with Ollama

Run a chatbot, generate text embeddings, or answer questions using a small collection of sample documents. Each folder is a standalone Python project that connects to a local Ollama server.

| Project | What you can do | Ollama model |
| --- | --- | --- |
| [Qwen3 4B](Model_Qwen3%204B/README.md) | Chat about MLOps and watch answers stream in the terminal | `qwen3:4b-q4_K_M` |
| [Qwen3 8B](Qwen3-8B/README.md) | Chat in the terminal or send a message over HTTP | `qwen3:8b-q4_K_M` |
| [Qwen3 Embedding 0.6B](Model_Qwen3_Embedding%200.6B/README.md) | Generate vectors, search documents by meaning, or try retrieval-augmented generation (RAG) | `qwen3-embedding:0.6b` plus the 8B model for RAG |

## Quick start

Install Python 3.10 or newer and [Ollama](https://ollama.com/download). In PowerShell, run `ollama list` to check that the server is reachable. If the connection fails, start Ollama or run `ollama serve` in a separate terminal. The examples use `http://localhost:11434`.

From the repository root, choose **one** project and download its model.

### MLOps chat

```powershell
Set-Location "Model_Qwen3 4B"
ollama pull qwen3:4b-q4_K_M
```

### General chat

```powershell
Set-Location "Qwen3-8B"
ollama pull qwen3:8b-q4_K_M
```

### Embeddings and search

```powershell
Set-Location "Model_Qwen3_Embedding 0.6B"
ollama pull qwen3-embedding:0.6b
```

### Install and run

Stay in the folder you chose. Create a virtual environment and launch the interactive example.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

In either chatbot, try asking `How does MLflow track experiments?` Type `clear` to reset the conversation or `exit` to quit. In the embedding example, enter a sentence to generate its vector.

## Search and answer questions

After setting up the embedding project, run these commands from its folder. Both demos use sample documents included in the scripts.

```powershell
# Find documents related to a question
.\.venv\Scripts\python.exe similarity.py

# Retrieve relevant text and use Qwen3 8B to generate an answer
ollama pull qwen3:8b-q4_K_M
.\.venv\Scripts\python.exe rag.py
```

Try asking `Which tool tracks machine learning experiments?` in both demos to compare the search results with the generated answer.

## Local APIs

Run the command for your project from its folder after installing dependencies. Use separate terminals to run both services at once.

| Project | Start the server | Interactive docs |
| --- | --- | --- |
| Qwen3 8B | `.\.venv\Scripts\python.exe -m uvicorn api:app --port 8000` | [Chat API](http://127.0.0.1:8000/docs) |
| Qwen3 Embedding | `.\.venv\Scripts\python.exe -m uvicorn api:app --port 8001` | [Embedding API](http://127.0.0.1:8001/docs) |

Open the interactive docs to test a request with one of these JSON bodies.

| Endpoint | Request body | Result |
| --- | --- | --- |
| `POST /chat` | `{"message":"What is MLflow?"}` | A generated answer in `response` |
| `POST /embed` | `{"text":"MLflow tracks experiments."}` | A vector in `embedding` and its length in `dimensions` |
| `POST /embed/batch` | `{"documents":["Docker packages applications.","Kubernetes manages containers."]}` | One vector per document in `embeddings` |

Each `/chat` request starts a fresh conversation. Use the terminal chatbot for follow-up questions that depend on previous messages.

Both services expose `GET /` for API status. If a POST request returns HTTP 503, run `ollama list` to check that Ollama is reachable and the required model tag is installed.
