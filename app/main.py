from fastapi import FastAPI, HTTPException
from app.schemas import IndexRequest, AskRequest
from app.services.code_loader import load_code_files
from app.services.chunker import chunk_code
from app.services.vector_store import add_code_chunk, search_relevant_code
from app.services.prompt_builder import build_prompt
from app.services.llm_client import call_llm

app = FastAPI(title="AI Code Assistant - Mini Copilot")


@app.get("/")
def health_check():
    return {"status": "AI Code Assistant API is running"}


@app.post("/index-codebase")
def index_codebase(request: IndexRequest):
    try:
        files = load_code_files(request.folder_path)
        total_chunks = 0

        for file_index, file in enumerate(files):
            chunks = chunk_code(file["content"])

            for chunk_index, chunk in enumerate(chunks):
                chunk_id = f"{file_index}_{chunk_index}"
                add_code_chunk(
                    chunk_id=chunk_id,
                    code=chunk,
                    file_path=file["file_path"]
                )
                total_chunks += 1

        return {
            "message": "Codebase indexed successfully",
            "files_indexed": len(files),
            "chunks_created": total_chunks
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ask")
def ask_code_assistant(request: AskRequest):
    try:
        retrieved_chunks = search_relevant_code(request.question)
        prompt = build_prompt(
            question=request.question,
            retrieved_chunks=retrieved_chunks,
            task_type=request.task_type
        )
        answer = call_llm(prompt)

        return {
            "question": request.question,
            "task_type": request.task_type,
            "answer": answer,
            "retrieved_context": retrieved_chunks.get("metadatas", [[]])[0]
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))