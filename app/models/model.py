from pydantic import BaseModel

class Document(BaseModel):
    id: int
    title: str
    category: str
    excerpt: str

class DocumentDetails(Document):
    content: str
    summary: str

class PaginatedDocuments(BaseModel):
    total: int
    page: int
    page_size: int
    total_pages: int
    data: list[Document]
