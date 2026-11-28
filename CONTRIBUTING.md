# Contributing

Thanks for considering a contribution.

## Principles

- The core must remain deterministic and must not add LLM, neural-network, embedding, or model-inference dependencies.
- Never describe a language as supported until its rules and regression fixtures have been reviewed by fluent speakers.
- Do not add functionality intended to conceal copied content, spoof provenance, or evade plagiarism/provenance checks.
- Preserve source and attribution metadata when adapting authorized material.
- Prefer small, explainable rules over broad, risky substitutions.

## Development

```bash
pip install -e ".[api,dev]"
pytest
```

Add tests for every new rule, including positive examples, non-matching examples, punctuation and capitalization. Include licence and attribution details for any external lexicon or language resource.

## Pull requests

Describe the problem, the rule or API behaviour being changed, supported languages, test evidence, and any third-party resources or licences involved.
