from fastapi import APIRouter, UploadFile, File, HTTPException

import shutil
from pathlib import Path
import tempfile

from app.services.pdf_Services import PDFService
from app.services.chunking_service import ChunkService
from app.services.vector_Store import VectorStoreService


router = APIRouter()

chunker = ChunkService(
    chunk_size=800,
    chunk_overlap=100
)

vector_store_service = VectorStoreService()


@router.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...)
):

    # --------------------------------------------------
    # Validate PDF
    # --------------------------------------------------

    if not file.filename.lower().endswith(".pdf"):

        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    # --------------------------------------------------
    # Save temporary PDF
    # --------------------------------------------------

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as temp_file:

        temp_path = Path(
            temp_file.name
        )

        shutil.copyfileobj(
            file.file,
            temp_file
        )

    try:

        # --------------------------------------------------
        # Extract PDF text
        # --------------------------------------------------

        extracted_pages = PDFService.extract_content(
            temp_path
        )

        # --------------------------------------------------
        # Create chunks
        # --------------------------------------------------

        chunks = chunker.create_chunks(
            pages=extracted_pages,
            source_file=file.filename
        )

        # --------------------------------------------------
        # Create / update FAISS vector database
        # --------------------------------------------------

        vector_store_service.create_vector_store(
            chunks
        )

        # --------------------------------------------------
        # Response
        # --------------------------------------------------

        return {
            "filename": file.filename,
            "total_pages": len(extracted_pages),
            "total_chunks": len(chunks),
            "message": "PDF processed and vector database created successfully."
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Error processing PDF: {str(e)}"
        )

    finally:

        if temp_path.exists():

            temp_path.unlink()