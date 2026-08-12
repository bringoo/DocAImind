from app.services.vector_Store import VectorStoreService


class RetrievalService:

    def __init__(self):
        self.vector_store_service = VectorStoreService()

    def retrieve(self, query: str, k: int = 4):

        vector_store = self.vector_store_service.load_vector_store()

        if vector_store is None:
            raise Exception("Vector database not found.")

        results = vector_store.similarity_search_with_score(
            query=query,
            k=k
        )

        MAX_DISTANCE = 1.50

        relevant_docs = []
        seen = set()

        print("\n==============================")
        print("RETRIEVAL DEBUG")
        print("Question:", query)

        for i, (doc, score) in enumerate(results, 1):

            source = doc.metadata.get("source", "Unknown")
            page = doc.metadata.get("page", "Unknown")
            chunk = doc.metadata.get("chunk", "Unknown")

            print(f"\nRESULT {i}")
            print("Score:", score)
            print("Source:", source)
            print("Page:", page)
            print("Chunk:", chunk)

            # Create unique identifier
            doc_id = (source, page, chunk)

            if score <= MAX_DISTANCE and doc_id not in seen:

                relevant_docs.append(doc)
                seen.add(doc_id)

                print("Status: RELEVANT")

            else:

                print("Status: REJECTED/DUPLICATE")

        print("\nUnique relevant documents:", len(relevant_docs))
        print("==============================\n")

        return relevant_docs