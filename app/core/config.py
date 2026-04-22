from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    jwt_secret_key: str = "change-me-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 15

    openai_api_key: str = ""

    database_url: str = "sqlite:///./data.db"

    chroma_path: str = "./chroma_db"
    chroma_collection_name: str = "knowledge_base"


settings = Settings()
