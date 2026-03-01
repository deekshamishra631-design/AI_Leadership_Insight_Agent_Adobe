import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    MODEL_NAME = "gpt-4o-mini"
    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 200
    TOP_K = 5

settings = Settings()