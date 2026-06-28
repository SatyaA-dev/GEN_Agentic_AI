def build_prompt(question: str, retrieved_chunks, task_type: str):
    documents = retrieved_chunks.get("documents", [[]])[0]
    metadatas = retrieved_chunks.get("metadatas", [[]])[0]

    context_parts = []

    for code, metadata in zip(documents, metadatas):
        context_parts.append(
            f"File: {metadata.get('file_path')}\nCode:\n{code}"
        )

    context = "\n\n---\n\n".join(context_parts)

    task_instruction = {
        "explain": "Explain the code clearly in simple developer-friendly language.",
        "debug": "Find possible bugs, explain the issue, and suggest a fix.",
        "refactor": "Suggest a cleaner and more maintainable version of the code.",
        "optimize": "Suggest performance, readability, or design improvements.",
        "generate": "Generate code based on the user's request and existing project style.",
        "general": "Answer the user's question using the provided code context."
    }.get(task_type, "Answer the user's question using the provided code context.")

    return f"""
You are an AI Code Assistant.

Task:
{task_instruction}

Rules:
- Use only the provided code context when possible.
- Do not invent files or functions.
- Keep the answer concise and practical.
- If the context is not enough, say what information is missing.
- Include code only when useful.

Code Context:
{context}

User Question:
{question}

Answer:
"""