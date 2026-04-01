import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    ANTHROPIC_API_KEY: str = os.environ["ANTHROPIC_API_KEY"]
    SECRET_KEY: str = os.getenv("FLASK_SECRET_KEY", "dev-secret-change-me")
    DEBUG: bool = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    BOT_NAME: str = os.getenv("BOT_NAME", "Anchor")
    CITY_DATA_FILE: str = os.getenv("CITY_DATA_FILE", "city_data.yaml")
    BUS_DATA_FILE: str = os.getenv("BUS_DATA_FILE", "bus_data.yaml")
    DEFAULT_LANGUAGE: str = os.getenv("DEFAULT_LANGUAGE", "bg")
