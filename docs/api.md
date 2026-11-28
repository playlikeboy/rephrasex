# API reference

Run the service with `uvicorn rephrasex.api.app:app --reload`.

## `GET /health`

Returns service health.

## `POST /v1/analyze`

Accepts `text` and an optional explicit `language`. Returns script-based language hint, word/character/paragraph counts and whether the English starter pack is available.

## `POST /v1/adapt`

Accepts `text`, `language`, `mode`, `rights_status`, and optional `source_url` and `attribution`. Returns transformed text, applied rule IDs, source metadata and `review_required: true`.

HTTP 403 means the rights declaration is insufficient. HTTP 422 indicates invalid options or request fields. The first release does not fetch URLs and does not provide API-key authentication; deploy behind an authenticated gateway before exposing it publicly.
