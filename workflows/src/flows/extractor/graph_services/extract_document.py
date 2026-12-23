from __future__ import annotations

import logging
from typing import Any

from langchain_core.messages import HumanMessage

from flows.extractor.core.document_loader import load_document_text
from flows.extractor.models.results import ExtractDocumentResult
from flows.extractor.models.rules.missing_fields import find_missing_fields
from flows.extractor.prompts.extraction import extraction_system_message

logger = logging.getLogger(__name__)


class ExtractDocumentService:
    def __init__(self, *, structured_runnable: Any) -> None:
        self._structured_runnable = structured_runnable

    async def run(self, doc_link: str) -> ExtractDocumentResult:
        logger.info("Extracting business context from document: %s", doc_link)
        document_text = load_document_text(doc_link)
        context = await self._structured_runnable.ainvoke(
            [extraction_system_message(), HumanMessage(content=document_text)]
        )
        missing_fields = find_missing_fields(context)
        return ExtractDocumentResult(context=context, missing_fields=missing_fields)