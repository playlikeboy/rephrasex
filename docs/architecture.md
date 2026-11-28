# Architecture

RephraseX separates the deterministic core from the HTTP API and SDKs.

- **Core:** accepts caller-supplied text, rights declaration, language and style mode. It does not perform network requests.
- **Language packs:** contain reviewed regular-expression phrase rules and, in future releases, tokenizer/morphology adapters. Rules are explicit and testable.
- **API:** exposes analysis and adaptation. The adaptation endpoint enforces the rights declaration.
- **SDKs:** thin transport clients; they do not contain rewriting logic.

## Processing guarantees and limitations

- Same text + same pack version + same options produces the same result.
- Unsupported languages are returned unchanged rather than processed with the wrong language rules.
- The current rules are phrase-level and conservative. They are not a full syntactic paraphraser.
- The Markdown processor protects structural lines, blockquotes and fenced code. The initial list handling is conservative and leaves list lines unchanged.
- Every returned adaptation should be reviewed by an editor before publication.

## Future language packs

A pack should provide language identification hints, segmentation, phrase rules, morphology and tests. Each pack must document the resource provenance, licence, fluent reviewer and known limitations. Never infer support merely from script detection.
