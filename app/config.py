from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    API_KEY: str = "secret-token-123"
    
    model_config = {
        "env_file": ".env",
        "case_sensitive": True
    }

settings = Settings()