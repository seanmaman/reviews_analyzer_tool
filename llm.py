from langchain_ollama import ChatOllama
from config import OLLAMA_BASE_URL, OLLAMA_MODEL, OLLAMA_TEMPERATURE

def get_llm(model_name: str = None) -> ChatOllama:
    """Get LLM instance with specified model or default"""
    return ChatOllama(
        base_url=OLLAMA_BASE_URL,
        model=model_name or OLLAMA_MODEL,
        temperature=OLLAMA_TEMPERATURE,
    )
