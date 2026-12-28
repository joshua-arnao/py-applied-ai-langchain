import os

from dotenv import load_dotenv

load_dotenv()


class LangChainSettings:
    CHAT_MODEL: str = os.getenv("OPENAI_MODEL")
    EMBEDDING_MODEL: str = "text-embedding-3-small"

    DEFAULT_TEMPERATURE: float = 0.7
    LOW_TEMPERATURE: float = 0.1
    MAX_RETRIES: int = 3
    REASONING_EFFORT: str = "medium"

    SQLITE_DB_PATH: str = "data/chat_history.db"
    CHROMADB_PATH: str = "./data/langchain_chroma"

    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50
    TOP_K_RESULTS: int = 3

    COST_INPUT_PER_MILLION: float = 0.10
    COST_OUTPUT_PER_MILLIONS: float = 0.50

    @classmethod
    def validate(cls) -> None:
        if not os.getenv("OPENAI_API_KEY"):
            raise ValueError(
                "OPENAI_API_KEY NO ESTA CONFIGURADA"
                "Crea un archivo .env y pega tu APIKey"
            )


settings = LangChainSettings()
