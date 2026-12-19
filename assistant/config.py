from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "shop.db"
POLICY_FILE = DATA_DIR / "policy.txt"

OLLAMA_URL = "http://127.0.0.1:11434"
CHAT_MODEL = "qwen3:4b-instruct"
EMBED_MODEL = "nomic-embed-text"