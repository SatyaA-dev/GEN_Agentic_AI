from pydantic import BaseModel
from typing import Optional


class IndexRequest(BaseModel):
    folder_path: str


class AskRequest(BaseModel):
    question: str
    task_type: Optional[str] = "general"