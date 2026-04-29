from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    DATABASE_URL: str = Field(
        default="postgresql://postgres:Tishelayo@localhost:5432/event_db",
        env="DATABASE_URL"
    )
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()