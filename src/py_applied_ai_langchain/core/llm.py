"""Ciente LLM centralizado"""
from functools import lru_cache
from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings
from py_applied_ai_langchain.config.settings import settings


@lru_cache(maxsize=1)
def get_llm(temperature: float = None, reasoning_effort: str = "none") -> ChatOpenAI:
    return ChatOpenAI(
        model=settings.CHAT_MODEL,
        temperature=temperature or settings.DEFAULT_TEMPERATURE,
        max_retries=settings.MAX_RETRIES,
        reasoning_effort=reasoning_effort or settings.REASONING_EFFORT
    )


@lru_cache(maxsize=1)
def get_embedding() -> OpenAIEmbeddings:
    """Retorna el cliente para embedding"""
    return OpenAIEmbeddings(
        model=settings.EMBEDDING_MODEL
    )
