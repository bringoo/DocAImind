from app.services.pdf_Services import PDFService
from app.services.chunking_service import ChunkService
from app.services.vector_Store import VectorStoreService

# Initialize services
pdf_service = PDFService()
chunk_service = ChunkService()
vector_service = VectorStoreService()

# Replace with the path to one of your uploaded PDFs
pdf_path = r"D:\research\research\new HTM Activation.pdf"
# Extract pages
pages = pdf_service.extract_content(pdf_path)

# Create chunks
chunks = chunk_service.create_chunks(
    pages=pages,
    source_file=pdf_path
)

print(f"Total Chunks: {len(chunks)}")

# Create FAISS index
vector_service.create_vector_store(chunks)

print("✅ Vector Store Created Successfully!")