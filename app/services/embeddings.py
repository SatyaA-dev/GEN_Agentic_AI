from sentence_transformers import SentenceTransformer
from app.config import EMBEDDING_MODEL

embedding_model = SentenceTransformer(EMBEDDING_MODEL, trust_remote_code=True)


def create_embedding(text: str):
    return embedding_model.encode(text).tolist