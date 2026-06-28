import chromadb
from app.config import CHROMA_COLLECTION_NAME
from app.services.embeddings import create_embedding

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name=CHROMA_COLLECTION_NAME
)


def add_code_chunk(chunk_id: str, code: str, file_path: str):
    embedding = create_embedding(code)

    collection.add(
        ids=[chunk_id],
        documents=[code],
        embeddings=[embedding],
        metadatas=[{"file_path": file_path}]
    )


def search_relevant_code(query: str, top_k: int = 3):
    query_embedding = create_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results