from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from app.models.model import PaginatedDocuments, DocumentDetails
from app.services.service import search_documents, get_document_by_id

router = APIRouter()

@router.get("/generate", response_model=PaginatedDocuments)
def generate_documents(
    search: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=50)
):
    try:
        result = search_documents(
            search_term=search,
            page=page,
            page_size=page_size
        )
        return result
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(e)}"
        )

@router.get("/document/{document_id}", response_model=DocumentDetails)
def get_document(document_id: int):
    if document_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Invalid ID."
        )

    try:
        document = get_document_by_id(document_id)

        if document is None:
            raise HTTPException(
                status_code=404,
                detail=f"Document not found."
            )

        return document
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(e)}"
        )
