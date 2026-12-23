from __future__ import annotations

from typing import Any, List

from typing_extensions import TypedDict


class State(TypedDict, total=False):
    business_context: Any
    doc_link: str
    missing_fields: List[str]