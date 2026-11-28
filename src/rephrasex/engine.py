"""Deterministic text adaptation with conservative Markdown preservation."""

from __future__ import annotations

import re
from .languages import en as _english_pack  # noqa: F401 - register bundled English rules
from .languages.base import get_pack
from .models import (
    AdaptationOptions,
    AdaptationResult,
    ContentRights,
    RightsRequiredError,
)

_ALLOWED_RIGHTS = {
    ContentRights.OWNED,
    ContentRights.LICENSED,
    ContentRights.PERMISSION_GRANTED,
}

def _is_protected_line(line: str, in_code_block: bool) -> bool:
    stripped = line.lstrip()
    if in_code_block or not stripped:
        return True
    if stripped.startswith(("#", ">", "```", "~~~", "|", "![", "<http://", "<https://")):
        return True
    if re.match(r"^(?:[-*+] |\d+[.)] )", stripped):
        # Keep list structure and avoid changing quoted/task syntax in this initial release.
        return True
    return False


def _apply_case(source: str, replacement: str) -> str:
    if source.isupper():
        return replacement.upper()
    if source[:1].isupper():
        return replacement[:1].upper() + replacement[1:]
    return replacement


def _rewrite_line(line: str, pack, mode: str) -> tuple[str, list[str]]:
    rewritten = line
    applied: list[str] = []
    for rule in pack.rules:
        if mode not in rule.modes:
            continue

        def replace(match: re.Match[str]) -> str:
            return _apply_case(match.group(0), rule.replacement)

        rewritten, count = rule.pattern.subn(replace, rewritten)
        if count:
            applied.extend([rule.rule_id] * count)
    return rewritten, applied


def adapt_text(
    text: str,
    *,
    rights: ContentRights | str,
    options: AdaptationOptions | None = None,
    source_url: str | None = None,
    attribution: str | None = None,
) -> AdaptationResult:
    """Adapt authorized text using a deterministic language pack.

    The core intentionally does not fetch URLs. The caller supplies text and an
    explicit rights declaration. Unsupported language packs return the source
    unchanged rather than applying rules from the wrong language.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    try:
        rights_value = ContentRights(rights)
    except ValueError as exc:
        raise RightsRequiredError("A recognized rights declaration is required") from exc
    if rights_value not in _ALLOWED_RIGHTS:
        raise RightsRequiredError(
            "Full-content adaptation requires owned, licensed, or permission_granted rights"
        )

    chosen = options or AdaptationOptions()
    pack = get_pack(chosen.language)
    if pack is None:
        return AdaptationResult(
            text=text,
            language=chosen.language,
            mode=chosen.mode,
            source_url=source_url,
            attribution=attribution,
        )

    output: list[str] = []
    applied: list[str] = []
    changed_paragraphs = 0
    in_code = False

    for line in text.splitlines(keepends=True):
        bare = line.rstrip("\r\n")
        ending = line[len(bare):]
        if bare.lstrip().startswith(("```", "~~~")):
            in_code = not in_code
            output.append(line)
            continue
        if _is_protected_line(bare, in_code):
            output.append(line)
            continue
        rewritten, line_rules = _rewrite_line(bare, pack, chosen.mode)
        output.append(rewritten + ending)
        if rewritten != bare:
            changed_paragraphs += 1
            applied.extend(line_rules)

    # splitlines(keepends=True) returns [] for empty input, which is correct.
    return AdaptationResult(
        text="".join(output),
        language=pack.code,
        mode=chosen.mode,
        applied_rules=tuple(applied),
        changed_paragraphs=changed_paragraphs,
        source_url=source_url,
        attribution=attribution,
    )
