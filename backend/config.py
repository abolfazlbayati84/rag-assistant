from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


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
    # Embedding Model
    # -----------------------------
    EMBEDDING_MODEL: str = "text-embedding-3-small"

    # -----------------------------
    # LLM
    # -----------------------------
    LLM_PROVIDER: str = "openai"
    LLM_MODEL: str = "gpt-4o-mini"

    # -----------------------------
    # API Keys
    # -----------------------------
    OPENAI_API_KEY: str = ""
    ANTHROPIC_API_KEY: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


config = Settings()