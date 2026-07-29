from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    LLM_API_TOKEN: str
    LLM_API_URL: str

    class Config:
        env_file = ".env"


settings = Settings()