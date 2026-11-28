"""Public data models for the RephraseX engine."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Literal


class ContentRights(str, Enum):
    OWNED = "owned"
    LICENSED = "licensed"
    PERMISSION_GRANTED = "permission_granted"
    RESEARCH_ONLY = "research_only"
    UNKNOWN = "unknown"


class RightsRequiredError(ValueError):
    """Raised when full-text adaptation lacks an adequate rights declaration."""


Mode = Literal["standard", "simple", "formal", "concise"]


@dataclass(frozen=True)
class AdaptationOptions:
    mode: Mode = "standard"
    language: str = "en"
    preserve_quotes: bool = True

    def __post_init__(self) -> None:
        if self.mode not in {"standard", "simple", "formal", "concise"}:
            raise ValueError(f"Unsupported mode: {self.mode}")
        if not self.language or len(self.language) > 16:
            raise ValueError("language must be a non-empty language tag")


@dataclass(frozen=True)
class AdaptationResult:
    text: str
    language: str
    mode: str
    applied_rules: tuple[str, ...] = field(default_factory=tuple)
    changed_paragraphs: int = 0
    source_url: str | None = None
    attribution: str | None = None
