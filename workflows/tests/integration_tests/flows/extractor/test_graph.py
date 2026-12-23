from __future__ import annotations

import pytest

from flows.extractor.core.container import set_extract_document_service_for_tests
from flows.extractor.graph import graph
from flows.extractor.graph_services.extract_document import ExtractDocumentService
from flows.extractor.models.business_context import BusinessContext, BusinessIdentity
from flows.extractor.models.results import ExtractDocumentResult


class StubExtractDocumentService(ExtractDocumentService):
    def __init__(self) -> None:
        super().__init__(structured_runnable=object())

    async def run(self, doc_link: str) -> ExtractDocumentResult:
        return ExtractDocumentResult(
            context=BusinessContext(
                business_identity=BusinessIdentity(business_name="Ported Co"),
            ),
            missing_fields=[],
        )


@pytest.mark.anyio
async def test_extractor_graph_invoke_with_fake_service() -> None:
    service = StubExtractDocumentService()
    set_extract_document_service_for_tests(service)
    try:
        result = await graph.ainvoke(
            {
                "doc_link": "http://localhost/files/test.pdf",
                "business_context": {},
                "missing_fields": [],
            }
        )
    finally:
        set_extract_document_service_for_tests(None)

    assert result["business_context"]["business_identity"]["business_name"] == "Ported Co"
    assert isinstance(result["missing_fields"], list)