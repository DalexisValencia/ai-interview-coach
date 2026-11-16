from pydantic_settings import BaseSettings, SettingsConfigDict

# Tells Pydantic that these values 
# come from configuration sources, including environment variables
class Settings(BaseSettings):
    enviroment: str = "development" # Indentifies the current environment.
    debug:bool = True # Controls whether development debuggingg is enabled.
    use_mock_ai: bool = True # Determines whetner the application uses the mock evaluator.
    openai_api_key: str = "" # Stores the API key without hardcoding it in Python.
    log_level: str = "INFO" # Controls how much information gets logged
    cors_origin: list[str] = [
        "http://localhost:5173"
    ]

    # Configures how Pydantic reads the .env file
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_enconding="utf-8",
        extra="ignore"
    )
    
    database_url: str | None = None

# Creates one settings instance that other modules can import 
settings = Settings()