from pathlib import Path

from langchain_community.vectorstores import FAISS

from app.services.embedding_Service import EmbeddingService


class VectorStoreService:

    def __init__(self):

        self.embedding_model = EmbeddingService().get_embedding_model()

        self.db_path = str(
            Path(__file__).resolve().parent.parent.parent / "vector_db"
        )

    def create_vector_store(self, documents):

        vector_store = FAISS.from_documents(
            documents=documents,
            embedding=self.embedding_model
        )

        vector_store.save_local(self.db_path)

        return vector_store

    def add_documents(self, documents):

        vector_store = self.load_vector_store()

        # If no vector database exists yet,
        # create the first one.
        if vector_store is None:
            return self.create_vector_store(documents)

        # Add new PDF chunks to existing database
        vector_store.add_documents(documents)

        # Save updated database
        vector_store.save_local(self.db_path)

        return vector_store

    def load_vector_store(self):

        db_path = Path(self.db_path)

        if not db_path.exists():
            return None

        return FAISS.load_local(
            self.db_path,
            self.embedding_model,
            allow_dangerous_deserialization=True
        )