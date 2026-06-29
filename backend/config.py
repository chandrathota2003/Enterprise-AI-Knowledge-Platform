from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    APP_NAME: str
    APP_ENV: str

    CHROMA_PERSIST_DIR: str
    UPLOAD_DIR: str

    EMBED_MODEL: str

    CHUNK_SIZE: int
    CHUNK_OVERLAP: int

    TOP_K_RESULTS: int

    GROQ_API_KEY: str
    GROQ_MODEL: str

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()