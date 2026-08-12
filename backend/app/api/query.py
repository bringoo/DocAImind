from fastapi import APIRouter

from pydantic import BaseModel

from app.services.rag_service import RAGService


router = APIRouter()

rag = RAGService()


class QueryRequest(BaseModel):
    question: str


@router.post("/query")
def query(request: QueryRequest):

    return rag.ask(request.question)