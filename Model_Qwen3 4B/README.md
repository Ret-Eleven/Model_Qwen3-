# Qwen3 4B MLOps Assistant

Chat with Qwen3 4B in your terminal through Ollama. The assistant is configured to explain machine learning, MLflow, Docker, Kubernetes, CI/CD, and infrastructure. Answers stream as they are generated, and you can ask follow-up questions within the same session.

## Quick start on Windows

Install [Python](https://www.python.org/downloads/) and [Ollama](https://ollama.com/download/windows). Start Ollama, then open PowerShell in the folder containing `main.py` and `requirements.txt`.

Create a virtual environment and install the Python client.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Download the chat model once.

```powershell
ollama pull qwen3:4b-q4_K_M
```

Start the assistant with this command each time you want to chat.

```powershell
.\.venv\Scripts\python.exe main.py
```

## Using the assistant

At the `You:` prompt, try asking **What does MLflow track during a training run?** Then ask **Can you show me a Python example?**

| Command | Effect |
| --- | --- |
| `clear` | Forget the conversation and keep the MLOps system prompt. |
| `exit` | Close the assistant and discard the session history. |

## Configuration

Edit `MODEL_NAME` in [main.py](main.py) to switch to another chat model available in Ollama. Edit the system message in `messages` to change the assistant's focus. The script uses Ollama directly and does not load the separate `Qwen3-Embedding` folders.

## Troubleshooting

- **Connection error** — Check that Ollama is running. If needed, run `ollama serve` in a separate terminal and leave it open.
- **Model not found** — Run `ollama list` and compare the installed name with `MODEL_NAME`. For the default model, repeat the download command above.
- **Missing Python module** — Run the installation and launch commands with the same virtual environment.
