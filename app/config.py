import os
from dotenv import load_dotenv

load_dotenv()

CHROMA_COLLECTION_NAME = "code_assistant_collection"
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
LLM_MODEL = os.getenv("LLM_MODEL", "codellama:7b-instruct")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "jinaai/jina-embeddings-v2-base-code")