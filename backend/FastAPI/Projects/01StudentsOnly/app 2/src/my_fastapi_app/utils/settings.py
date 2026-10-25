from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

CURRENT_FILE = Path(__file__).resolve()
ROOT_DIR = CURRENT_FILE.parent.parent.parent.parent
ENV_PATH = ROOT_DIR / ".env"
# print("----> ",  ROOT_DIR)

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=ENV_PATH, extra="ignore")

    DB_CONNECTION: str
    SECRET_KEY: str 
    ALGORITHM: str
    EXP_TIME: int

settings = Settings() # I can just do settings.dbconnection to get the variable val