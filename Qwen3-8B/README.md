# Qwen3 8B MLOps chatbot

Ask questions about MLflow, Docker, Kubernetes, CI/CD, and machine learning using Qwen3 8B running locally through Ollama. Use the terminal for follow-up questions or call the FastAPI server for independent requests.

## Set up on Windows

Install Python 3 and [Ollama](https://ollama.com/download/windows). Start Ollama, then open PowerShell in the folder containing this README.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
ollama pull qwen3:8b-q4_K_M
ollama list
```

Check that `qwen3:8b-q4_K_M` appears in the list. The commands below use the virtual environment directly, so you can skip activation.

## Chat in the terminal

```powershell
.\.venv\Scripts\python.exe main.py
```

Try asking `What does MLflow track during training?` and then `How do I compare two runs?` The chatbot keeps conversation history in memory for the current session. Type `clear` to reset the conversation or `exit` to quit.

## Run the API

```powershell
.\.venv\Scripts\python.exe -m uvicorn api:app --host 127.0.0.1 --port 8000
```

Leave the server running. Open [Swagger UI](http://127.0.0.1:8000/docs) or use a second PowerShell window to test both endpoints.

```powershell
Invoke-RestMethod -Uri 'http://127.0.0.1:8000/'

$body = @{ message = 'How does Docker help with model deployment?' } | ConvertTo-Json
$result = Invoke-RestMethod -Uri 'http://127.0.0.1:8000/chat' -Method Post -ContentType 'application/json' -Body $body
$result.response
```

- **GET `/`** returns the model name and API status. This checks the web server only.
- **POST `/chat`** takes a JSON object with a `message` string and returns `model` and `response`. Each request starts a fresh conversation, so include any necessary context in the message.

Press **Ctrl+C** in the server terminal to stop the API.

## Configuration

Both entry points use [chatbot.py](chatbot.py). It connects to `http://localhost:11434`, disables thinking, and sets a 4,096-token context window with up to 2,048 generated tokens per reply.

The included [Modelfile](Modelfile) is optional. The Python code loads the base model directly and supplies its own system prompt and generation settings. Editing the Modelfile alone will have no effect on either entry point.

## Troubleshooting

- **Ollama connection failed** — Start the Ollama app or run `ollama serve` in a separate terminal if the service is stopped.
- **HTTP 503 from `/chat`** — Run `ollama list` to check the connection and model tag. If the model is missing, repeat the pull command. Try the same prompt in the terminal chatbot to see the underlying error.
- **HTTP 422 from `/chat`** — Check that the request uses `application/json` and includes a string named `message`.
