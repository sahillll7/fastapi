from pydantic_settings import BaseSettings , SettingsConfigDict
from pydantic import SecretStr

class settings(BaseSettings):
    model_config=SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8'
    )

    secret_key:SecretStr
    algorithm:str = 'HS256'
    default_expire_minutes:int = 30

settings=settings()