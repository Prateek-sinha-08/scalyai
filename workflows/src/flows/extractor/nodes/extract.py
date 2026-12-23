from __future__ import annotations

import logging
from typing import Any

from flows.extractor.core.container import get_extract_document_service
from flows.extractor.state import State

logger = logging.getLogger(__name__)


async def extract_node(state: State) -> dict[str, Any]:
    logger.info("Starting extractor node")
    doc_link = state.get("doc_link", "")
    service = get_extract_document_service()
    result = await service.run(doc_link)
    return {
        "business_context": result.context.model_dump(),
        "missing_fields": result.missing_fields,
    }