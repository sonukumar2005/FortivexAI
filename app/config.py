import os
from dotenv import load_dotenv

load_dotenv()

COHERE_API_KEY = os.getenv("COHERE_API_KEY")
COHERE_MODEL = os.getenv("COHERE_MODEL")

if not COHERE_API_KEY:
    raise ValueError("COHERE_API_KEY is missing in .env")

if not COHERE_MODEL:
    raise ValueError("COHERE_MODEL is missing in .env")