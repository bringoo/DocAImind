from langchain_openai import OpenAIEmbeddings
from app.core.config import settings


class EmbeddingService:

    def __init__(self):

        self.embeddings = OpenAIEmbeddings(
            model="text-embedding-3-small",
            api_key=settings.OPENAI_API_KEY
        )

    def get_embedding_model(self):
        return self.embeddings