from app.services.vector_Store import VectorStoreService


class RetrievalService:

    def __init__(self):

        self.vector_store_service = VectorStoreService()

    def retrieve(self, query, k=4):

        vector_store = self.vector_store_service.load_vector_store()

        if vector_store is None:
            raise Exception("Vector database not found.")

        return vector_store.similarity_search(
            query=query,
            k=k
        )