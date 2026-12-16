import os

from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL")
if not API_URL:
    raise ValueError("API_URL is not configured")

DATABASE_PATH = os.getenv("DATABASE_PATH")
if not DATABASE_PATH:
    raise ValueError("DATABASE_PATH is not configured")

try:
    API_TIMEOUT = int(os.getenv("API_TIMEOUT", "10"))
except ValueError:
    raise ValueError("API_TIMEOUT must be a valid integer")

try:
    MAX_RETRIES = int(os.getenv("MAX_RETRIES", "3"))
except ValueError:
    raise ValueError("MAX_RETRIES must be a valid integer")

if MAX_RETRIES <= 0:
    raise ValueError("MAX_RETRIES must be greater than 0")

if API_TIMEOUT <= 0:
    raise ValueError("API_TIMEOUT must be greater than 0")

LOG_FILE = "etl_pipeline.log"