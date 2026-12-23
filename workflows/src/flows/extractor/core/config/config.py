from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class ExtractorConfig:
    model_name: str
    temperature: float
    openrouter_api_key: str
    openrouter_base_url: str

    @classmethod
    def from_env(cls) -> ExtractorConfig:
        load_dotenv()
        api_key = os.getenv("OPENROUTER_API_KEY")
        base_url = os.getenv("OPENROUTER_BASE_URL")
        if not api_key or not api_key.strip():
            raise ValueError("OPENROUTER_API_KEY is required")
        if not base_url or not base_url.strip():
            raise ValueError("OPENROUTER_BASE_URL is required")
        return cls(
            model_name=os.getenv("MODEL_NAME", "inception/mercury-2"),
            temperature=float(os.getenv("TEMPERATURE", "0.1")),
            openrouter_api_key=api_key,
            openrouter_base_url=base_url,
        )