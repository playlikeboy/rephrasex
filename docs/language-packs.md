# Language packs

## Current support

| Language | Hint detection | Rewrite rules | Status |
|---|---:|---:|---|
| English (`en`) | Yes | Yes | Starter rules |
| Hindi (`hi`) | Devanagari script hint | No | Scaffold only |
| Arabic (`ar`) | Arabic script hint | No | Scaffold only |
| Russian (`ru`) | Cyrillic script hint | No | Scaffold only |
| Japanese (`ja`) | Hiragana/Katakana hint | No | Scaffold only |
| Chinese (`zh`) | CJK script hint | No | Scaffold only |
| Korean (`ko`) | Hangul script hint | No | Scaffold only |

Script detection is only a hint and is not a language-identification model. It cannot reliably distinguish every language written in the Latin or shared scripts.

## Adding a pack

1. Add a module under `src/rephrasex/languages/`.
2. Register a `LanguagePack` with explicit deterministic rules.
3. Record resource provenance and licences.
4. Add unit and regression tests, including non-matches and morphology-sensitive examples.
5. Have fluent speakers review the examples before marking the language as supported.

Third-party dictionaries must not be copied into this repository until their redistribution terms have been reviewed.
