"""Deterministic, rights-aware content adaptation."""

from .engine import adapt_text
from .models import (
    AdaptationOptions,
    AdaptationResult,
    ContentRights,
    RightsRequiredError,
)

__all__ = [
    "AdaptationOptions",
    "AdaptationResult",
    "ContentRights",
    "RightsRequiredError",
    "adapt_text",
]
