from __future__ import annotations

from langchain_community.document_loaders import PyMuPDFLoader


def load_document_text(doc_link: str) -> str:
    docs = PyMuPDFLoader(doc_link).load()
    return "\n".join(doc.page_content for doc in docs)