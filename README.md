# RephraseX

**A deterministic, multilingual-ready content adaptation engine.**

RephraseX is an offline-first Python library and API foundation for editing content that you own, have licensed, or are authorized to adapt. It uses explicit linguistic rules and dictionaries; it does not use LLMs, neural networks, embeddings, or hosted AI services.

> **Content rights:** RephraseX is not a tool for disguising copied work or evading plagiarism/provenance checks. Before adapting or republishing an article, make sure you have the necessary rights. The API requires an explicit rights declaration for full-content adaptation and retains source/attribution metadata in its result.

## Current status

This is an early, deliberately small foundation:

- Python core with deterministic, explainable phrase rules.
- FastAPI endpoints for analysis and authorized adaptation.
- Markdown-aware paragraph processing that preserves headings, code blocks, blockquotes, tables, links and list markers.
- A language-pack interface with English starter rules and script-based language hints.
- TypeScript SDK starter.
- Unit tests and Docker support.

**Language coverage:** English is the only language with bundled rewrite rules in this initial release. The architecture is language-pack based; detection of another script does not imply that a rewrite pack exists for that language. Add and test each language pack independently before advertising support for it.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
pip install -e ".[api,dev]"
uvicorn rephrasex.api.app:app --reload
```

Open `http://127.0.0.1:8000/docs` for the interactive API documentation.

## Python usage

```python
from rephrasex import AdaptationOptions, ContentRights, adapt_text

result = adapt_text(
    "The team made use of the tool in order to improve the workflow.",
    rights=ContentRights.OWNED,
    options=AdaptationOptions(mode="simple"),
)

print(result.text)
print(result.applied_rules)
```

The engine is deterministic: the same input, language pack and options produce the same output. It does not promise semantic equivalence for arbitrary language or guarantee editorial quality. Review transformed content before publication.

## API example

```bash
curl -X POST http://127.0.0.1:8000/v1/adapt \\
  -H 'Content-Type: application/json' \\
  -d '{
    "text": "The team made use of the tool in order to improve the workflow.",
    "language": "en",
    "mode": "simple",
    "rights_status": "owned",
    "source_url": "https://example.com/my-article",
    "attribution": "Original article by Example Author"
  }'
```

The `rights_status` values accepted for full-content adaptation are `owned`, `licensed`, and `permission_granted`. `unknown` and `research_only` are not sufficient to authorize full-text adaptation.

## Modes

- `standard`: conservative phrase cleanup.
- `simple`: applies a small set of plain-language phrase rules.
- `formal`: applies a small set of formal-register phrase rules.
- `concise`: removes a limited set of redundant constructions.

Modes are policies over explicit rules, not separate models. Rules are intentionally conservative; there is no arbitrary thesaurus replacement.

## Repository layout

```text
src/rephrasex/       Python library and FastAPI app
sdk/typescript/      TypeScript client starter
examples/            Small usage examples
docs/                Design, language-pack and rights documentation
tests/               Determinism, rights-gate and API tests
```

## Development

```bash
pip install -e ".[api,dev]"
pytest
```

## Roadmap

1. Stabilize the Python core and document model.
2. Add reviewed English morphology and syntactic transformation rules.
3. Build a Hindi language pack with native-speaker review and test fixtures.
4. Add more language packs only when suitable licensed linguistic resources and regression suites are available.
5. Add batch jobs, quotas, API keys, billing and operational observability as a separate hosted service.

## Responsible ingestion

The first release accepts article text rather than fetching arbitrary URLs. A future ingestion service should verify access rights, respect site terms and robots policies where applicable, use SSRF protections, preserve canonical URLs and attribution, and avoid republishing restricted content.

## License

MIT. See [LICENSE](LICENSE). Third-party language resources or optional integrations may carry separate licences; review them individually before redistribution.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Contributions must include tests, document language coverage accurately, and must not add neural or model-backed dependencies to the core.
