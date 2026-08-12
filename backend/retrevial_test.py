from app.services.retrieval_service import RetrievalService

retriever = RetrievalService()

results = retriever.retrieve(
    "What is Artificial Intelligence?",
    k=3
)

print(f"Retrieved {len(results)} documents\n")

for i, doc in enumerate(results, start=1):
    print("=" * 60)
    print(f"Result {i}")
    print(f"Page: {doc.metadata['page']}")
    print(f"Chunk: {doc.metadata['chunk']}")
    print(doc.page_content[:300])