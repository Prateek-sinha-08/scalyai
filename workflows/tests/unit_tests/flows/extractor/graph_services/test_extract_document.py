from __future__ import annotations

from unittest.mock import patch

import pytest
from langchain_core.messages import HumanMessage

from flows.extractor.graph_services.extract_document import ExtractDocumentService
from flows.extractor.models.business_context import BusinessContext, BusinessIdentity
from flows.extractor.prompts.extraction import extraction_system_message


class FakeStructuredRunnable:
    def __init__(self, context: BusinessContext) -> None:
        self._context = context
        self.last_messages: list | None = None

    async def ainvoke(self, messages: list) -> BusinessContext:
        self.last_messages = messages
        return self._context


@pytest.mark.anyio
async def test_extract_document_service_orchestrates_load_and_llm() -> None:
    context = BusinessContext(
        business_identity=BusinessIdentity(business_name="Acme"),
    )
    runnable = FakeStructuredRunnable(context)
    service = ExtractDocumentService(structured_runnable=runnable)

    with patch(
        "flows.extractor.graph_services.extract_document.load_document_text",
        return_value="pdf-text",
    ) as load_text:
        result = await service.run("http://example.com/doc.pdf")

    load_text.assert_called_once_with("http://example.com/doc.pdf")
    assert runnable.last_messages is not None
    assert runnable.last_messages[0] == extraction_system_message()
    assert isinstance(runnable.last_messages[1], HumanMessage)
    assert runnable.last_messages[1].content == "pdf-text"
    assert result.context.business_identity is not None
    assert result.context.business_identity.business_name == "Acme"
    assert isinstance(result.missing_fields, list)