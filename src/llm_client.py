import ollama
import time
from typing import Generator

def get_available_models() -> list[str]:
    """Return list of locally available Ollama models"""
    try:
        models = ollama.list()
        return [m.model for m in models.models]
    except Exception:
        return []
    

def chat(
        model: str,
        messages: list[dict],
        system_prompt: str = None,
        temperature: float = 0.7,
) -> str:
    """Single turn chat - return full response as string"""
    full_messages = []
    if system_prompt:
        full_messages.append({"role": "system", "content": system_prompt})
    full_messages.extend(messages)

    response = ollama.chat(
        model=model, 
        messages = full_messages, 
        options={"temperature": temperature}
    )

    return response.message.content

def stream_chat(
        model: str, 
        messages: list[dict],
        system_prompt: str = None,
        temperature: float = 0.7,
) -> Generator[str, None, None]:
    """Streaming chat - yields response chunks as they arrive"""
    full_messages = []
    if system_prompt:
        full_messages.append({"role": "system", "content" : system_prompt})
    full_messages.extend(messages)

    stream = ollama.chat(
        model=model,
        messages=full_messages,
        stream=True, 
        options={"temperature": temperature}
    )

    for chunk in stream:
        if chunk.message.content:
            yield chunk.message.content

def get_model_info(model: str) -> dict:
    """Return model metadata"""
    try:
        info = ollama.show(model)
        return {
            "name" : model, 
            "parameters" : getattr(info, 'parameters', 'N/A'),
            "family" : getattr(info.modelinfo, 'general.architecture', 'N/A')
                       if hasattr(info, 'modelinfo') else 'N/A',
        }
    
    except Exception:
        return {"name" : model, "parameters": "N/A","family" : "N/A"}
    
def benchmark(model: str, prompt: str = "Count from 1 to 5") -> dict:
    """Measure tokens per second for a model"""
    start = time.time()
    response = ollama.chat(
        model=model, 
        messages=[{"role" : "user", "content" : prompt}]
    )

    elapsed = time.time() - start
    content = response.message.content
    n_words = len(content.split())

    return {
        "response" : content, 
        "elapsed_seconds" : round(elapsed, 2),
        "words": n_words,
        "words_per_sec": round(n_words / elapsed, 1)
    }