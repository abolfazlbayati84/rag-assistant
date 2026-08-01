from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv
from typing import ClassVar

load_dotenv()


class Settings(BaseSettings):
    """
    Central configuration for the RAG application.
    Values can be overridden using environment variables
    defined in a .env file.
    """

    # -----------------------------
    # Project directories
    # -----------------------------
    BASE_DIR: Path = Path(__file__).resolve().parent.parent
    DATA_DIR: Path = BASE_DIR / "data"
    UPLOAD_DIR: Path = DATA_DIR / "uploads"
    CHROMA_DB_DIR: Path = DATA_DIR / "chroma_db"

    # -----------------------------
    # Chunking
    # -----------------------------
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50

    # -----------------------------
    # Retrieval
    # -----------------------------
    TOP_K: int = 5

    # -----------------------------
    # Embedding Model
    # -----------------------------
    EMBEDDING_MODEL: str = "openai/text-embedding-3-small"
    EMBEDDING_PROVIDER: str = "openrouter"
    # -----------------------------
    # LLM
    # -----------------------------
    LLM_PROVIDER: str = "openrouter"
    LLM_MODEL: str = "openai/gpt-4o-mini"

    # -----------------------------
    # API
    # -----------------------------
    OPENROUTER_API_KEY: str = ""
    OPENROUTER_BASE_URL: str = "https://openrouter.ai/api/v1"

    # -----------------------------
    # Upload
    # -----------------------------
    ALLOWED_EXTENSIONS: ClassVar[set[str]] = {
        ".txt",
        ".pdf",
    }

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


config = Settings()