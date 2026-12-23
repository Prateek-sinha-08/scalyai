from __future__ import annotations

from langchain_openai import ChatOpenAI

from flows.extractor.core.config.config import ExtractorConfig
from flows.extractor.models.business_context import BusinessContext


def build_structured_extractor(config: ExtractorConfig):
    return ChatOpenAI(
        model=config.model_name,
        temperature=config.temperature,
        api_key=config.openrouter_api_key,
        base_url=config.openrouter_base_url,
    ).with_structured_output(BusinessContext)