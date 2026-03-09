# 🤖 Local LLM Chat

A fully local AI chat application powered by Ollama and Streamlit.
No internet. No API costs. No data leaving your machine.

## Why Local LLMs?
- Zero API costs — run unlimited conversations
- Complete privacy — data never leaves your machine
- No rate limits — as fast as your hardware allows
- Full control — swap models, tune parameters, customize behavior

## Features
- 💬 Streaming chat with real-time response rendering
- 🎭 System prompt presets — switch AI personality instantly
- ⚡ Live words/sec performance metric
- 🔧 Temperature control — tune creativity vs focus
- 📊 Built-in speed benchmark
- 🔄 Multi-turn conversation with full chat history
- 🤖 Auto-detects all locally installed Ollama models

## System Prompt Presets
- **Default Assistant** — general purpose helper
- **Data Science Tutor** — explains ML concepts with code
- **Code Reviewer** — senior engineer feedback on your code
- **Socratic Teacher** — guides you to answers through questions
- **ELI5** — explains anything like you're 5 years old
- **Custom** — write your own system prompt

## Setup
```bash
# Install Ollama
# Download from https://ollama.com/download

# Pull a model
ollama pull llama3.2

# Clone and run
git clone git@github.com:ankitmathur45/local-llm-chat.git
cd local-llm-chat
uv venv .venv --python 3.12
.venv\Scripts\activate
uv pip install -r requirements.txt
streamlit run app.py
```

## Recommended Models for 6GB VRAM
| Model | Size | Best For |
|-------|------|----------|
| llama3.2 | 2GB | Fast general chat |
| mistral | 4GB | Better reasoning |
| phi3 | 2GB | Coding tasks |
| gemma2 | 3GB | Balanced performance |

## Tech Stack
- Python 3.12
- Streamlit
- Ollama
- llama3.2 (default model)