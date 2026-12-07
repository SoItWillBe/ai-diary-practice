import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-6-luna")
LANGSMITH_TRACING: str = os.getenv("LANGSMITH_TRACING", "true")
LANGSMITH_API_KEY: str = os.getenv("LANGSMITH_API_KEY", "")
LANGSMITH_ENDPOINT: str = os.getenv("LANGSMITH_ENDPOINT", "")

