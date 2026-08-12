from langchain_openai import ChatOpenAI

from app.core.config import settings
from app.core.prompts import SYSTEM_PROMPT

from app.services.retrieval_service import RetrievalService


class RAGService:

    def __init__(self):

        self.llm = ChatOpenAI(
            model="gpt-4.1-mini",
            api_key=settings.OPENAI_API_KEY,
            temperature=0
        )

        self.retriever = RetrievalService()

    def ask(self, question):

        docs = self.retriever.retrieve(question)

        context = "\n\n".join(
            doc.page_content for doc in docs
        )

        prompt = SYSTEM_PROMPT.format(
            context=context,
            question=question
        )

        response = self.llm.invoke(prompt)

        citations = [
            {
                "page": d.metadata["page"],
                "chunk": d.metadata["chunk"]
            }
            for d in docs
        ]

        return {
            "answer": response.content,
            "citations": citations
        }