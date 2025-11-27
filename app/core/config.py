from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str
    APP_ENV: str
    API_PORT: int

    SECRET: str
    ALGORITHM: str
    ACCESS_TOKEN_DURATION: int

    MONGODB_URI: str
    MONGODB_DB_NAME: str
    MONGODB_PORT: int
    MONGODB_USER: str
    MONGODB_PASSWORD: str

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
