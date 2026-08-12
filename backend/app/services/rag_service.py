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

    def ask(self, question: str):

        # Retrieve relevant documents
        docs = self.retriever.retrieve(
            query=question,
            k=4
        )

        # No relevant information found
        if not docs:

            return {
                "answer": "Information not found in the provided document.",
                "citations": [],
                "retrieved_context": []
            }

        # --------------------------------------------------
        # Build context for LLM
        # --------------------------------------------------

        context_parts = []

        for doc in docs:

            source = doc.metadata.get(
                "source",
                "Unknown"
            )

            page = doc.metadata.get(
                "page",
                "Unknown"
            )

            chunk = doc.metadata.get(
                "chunk",
                "Unknown"
            )

            context_parts.append(
                f"[Source: {source} | Page: {page} | Chunk: {chunk}]\n"
                f"{doc.page_content}"
            )

        context = "\n\n".join(context_parts)

        # --------------------------------------------------
        # Create prompt
        # --------------------------------------------------

        prompt = SYSTEM_PROMPT.format(
            context=context,
            question=question
        )

        # --------------------------------------------------
        # Generate answer
        # --------------------------------------------------

        response = self.llm.invoke(prompt)

        # --------------------------------------------------
        # Citations
        # --------------------------------------------------

        citations = []

        seen_citations = set()

        for doc in docs:

            source = doc.metadata.get(
                "source",
                "Unknown"
            )

            page = doc.metadata.get(
                "page",
                "Unknown"
            )

            chunk = doc.metadata.get(
                "chunk",
                "Unknown"
            )

            citation_id = (
                source,
                page,
                chunk
            )

            if citation_id not in seen_citations:

                seen_citations.add(
                    citation_id
                )

                citations.append(
                    {
                        "source": source,
                        "page": page,
                        "chunk": chunk
                    }
                )

        # --------------------------------------------------
        # Retrieved Context
        # --------------------------------------------------

        retrieved_context = []

        for doc in docs:

            retrieved_context.append(
                {
                    "source": doc.metadata.get(
                        "source",
                        "Unknown"
                    ),
                    "page": doc.metadata.get(
                        "page",
                        "Unknown"
                    ),
                    "chunk": doc.metadata.get(
                        "chunk",
                        "Unknown"
                    ),
                    "content": doc.page_content
                }
            )

        # --------------------------------------------------
        # Final response
        # --------------------------------------------------

        return {
            "answer": response.content,
            "citations": citations,
            "retrieved_context": retrieved_context
        }