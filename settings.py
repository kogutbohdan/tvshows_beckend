from pydantic_settings import BaseSettings,SettingsConfigDict


class Settings(BaseSettings):
    db_user:str
    db_password:str
    db:str

    def get_url(self,driver="asyncpg"):
        return f"postgresql+{driver}://{self.db_user}:{self.db_password}@localhost:5432/{self.db}"


    model_config=SettingsConfigDict(
        env_file=".env"
    )


settings=Settings()