from __future__ import annotations

from dataclasses import dataclass

from flows.extractor.models.business_context import BusinessContext


@dataclass(frozen=True)
class ExtractDocumentResult:
    context: BusinessContext
    missing_fields: list[str]