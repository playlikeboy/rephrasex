"""HTTP API for the RephraseX library."""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, HttpUrl

from rephrasex import AdaptationOptions, ContentRights, RightsRequiredError, adapt_text
from rephrasex.language_detection import detect_language_hint

app = FastAPI(
    title="RephraseX API",
    version="0.1.0",
    description=(
        "Deterministic, rights-aware text adaptation. No LLMs or neural models. "
        "Full-text adaptation requires an explicit rights declaration."
    ),
)


class AnalyzeRequest(BaseModel):
    text: str = Field(min_length=1, max_length=200_000)
    language: str | None = Field(default=None, max_length=16)


class AdaptRequest(BaseModel):
    text: str = Field(min_length=1, max_length=200_000)
    language: str = Field(default="en", max_length=16)
    mode: str = Field(default="standard")
    rights_status: ContentRights
    source_url: HttpUrl | None = None
    attribution: str | None = Field(default=None, max_length=2_000)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "rephrasex"}


@app.post("/v1/analyze")
def analyze(request: AnalyzeRequest) -> dict[str, object]:
    text = request.text
    language = request.language or detect_language_hint(text)
    return {
        "language_hint": language,
        "word_count": len(text.split()),
        "character_count": len(text),
        "paragraph_count": len([part for part in text.split("\n\n") if part.strip()]),
        "rewrite_pack_available": language.split("-")[0].lower() == "en",
    }


@app.post("/v1/adapt")
def adapt(request: AdaptRequest) -> dict[str, object]:
    try:
        result = adapt_text(
            request.text,
            rights=request.rights_status,
            options=AdaptationOptions(mode=request.mode, language=request.language),
            source_url=str(request.source_url) if request.source_url else None,
            attribution=request.attribution,
        )
    except RightsRequiredError as exc:
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    return {
        "text": result.text,
        "language": result.language,
        "mode": result.mode,
        "changed_paragraphs": result.changed_paragraphs,
        "applied_rules": list(result.applied_rules),
        "source_url": result.source_url,
        "attribution": result.attribution,
        "review_required": True,
    }
