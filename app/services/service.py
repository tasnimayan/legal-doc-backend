from typing import Optional
from app.data.mock_documents import MOCK_DOCUMENTS
from app.models.model import Document, DocumentDetails, PaginatedDocuments
import math

def search_documents(search_term: Optional[str] = None, page: int = 1, page_size: int = 10) ->PaginatedDocuments:
    filtered_data = MOCK_DOCUMENTS

    if search_term:
        search_term_lower = search_term.lower()
        filtered_data = [
            doc for doc in MOCK_DOCUMENTS
            if search_term_lower in doc["title"].lower() or search_term_lower in doc["category"].lower()
        ]

    total = len(filtered_data)
    total_pages = math.ceil(total / page_size) if total > 0 else 0

    start_index = (page - 1) * page_size
    end_index = start_index + page_size
    paginated_data = filtered_data[start_index:end_index]

    documents = [
        Document(
            id=doc["id"],
            title=doc["title"],
            category=doc["category"],
            excerpt=doc["excerpt"]
        )
        for doc in paginated_data
    ]

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages,
        "data": documents
    }

def get_document_by_id(document_id: int) -> Optional[DocumentDetails]:
    for data in MOCK_DOCUMENTS:
        if data["id"] == document_id:
            return DocumentDetails(
                id=data["id"],
                title=data["title"],
                category=data["category"],
                excerpt=data["excerpt"],
                content=data["content"],
                summary=data["summary"]
            )
    return None
