# File: backend/app/api/ingest.py

# endpoint = POST /api/v1/ingest/pdf

from fastapi import APIRouter, UploadFile, File, HTTPException
from ..services.vector_store_service import vector_store_service
import google.api_core.exceptions
import pypdf
import io

router = APIRouter()


def _read_pdf_from_upload(file: UploadFile) -> str:
    """
    Reads the text content from an uploaded PDF file.
    """
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Invalid file type. Only PDFs are allowed.")

    try:
        # Read the file content into memory
        file_content = file.file.read()

        # Create a file-like object from the bytes
        pdf_stream = io.BytesIO(file_content)

        # Use pypdf to read the text
        reader = pypdf.PdfReader(pdf_stream)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""  # Add page text, or empty string if None

        if not text:
            raise HTTPException(status_code=400, detail="Could not extract text from PDF.")

        return text

    except Exception as e:
        # Catch pypdf errors or other issues
        raise HTTPException(status_code=500, detail=f"Error processing PDF: {str(e)}")


@router.post("/ingest/pdf", tags=["Ingestion"])
async def ingest_pdf(file: UploadFile = File(...)):
    """
    Uploads a PDF, extracts its text, chunks it,
    and stores the embeddings in the vector database.
    """
    print(f"Received file for ingestion: {file.filename}")

    # 1. Read PDF text
    try:
        document_text = _read_pdf_from_upload(file)
    except HTTPException as e:
        return e  # Return the HTTP exception directly

    # 2. Add text to vector store (chunking happens inside)
    try:
        doc_count = await vector_store_service.add_document(
            text=document_text,
            metadata={"source": file.filename}
        )

        return {
            "message": f"Successfully ingested '{file.filename}'",
            "total_chunks_added": doc_count
        }


    except google.api_core.exceptions.PermissionDenied as e:

        # This catches "403 Permission Denied" errors,

        # which almost always means an invalid API key.

        print(f"!!! GOOGLE API AUTHENTICATION ERROR: {e.message}")

        raise HTTPException(

            status_code=403,

            detail=f"Google API Permission Denied. Check your API key. Error: {e.message}"

        )


    except Exception as e:

        # Catch all other errors during ingestion

        print(f"!!! ERROR during ingestion: {str(e)}")

        raise HTTPException(

            status_code=500,

            detail=f"Error ingesting document: {str(e)}"

        )