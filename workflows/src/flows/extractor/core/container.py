from __future__ import annotations

from flows.extractor.core.config.config import ExtractorConfig
from flows.extractor.core.llm import build_structured_extractor
from flows.extractor.graph_services.extract_document import ExtractDocumentService

_service: ExtractDocumentService | None = None
_override_service: ExtractDocumentService | None = None


def _build_service(config: ExtractorConfig) -> ExtractDocumentService:
    runnable = build_structured_extractor(config)
    return ExtractDocumentService(structured_runnable=runnable)


def get_extract_document_service() -> ExtractDocumentService:
    global _service
    if _override_service is not None:
        return _override_service
    if _service is None:
        config = ExtractorConfig.from_env()
        _service = _build_service(config)
    return _service


def set_extract_document_service_for_tests(
    service: ExtractDocumentService | None,
) -> None:
    global _override_service
    _override_service = service