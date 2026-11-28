"""Interfaces and registry for language packs."""

from dataclasses import dataclass
from typing import Pattern
import re


@dataclass(frozen=True)
class RewriteRule:
    rule_id: str
    pattern: Pattern[str]
    replacement: str
    modes: frozenset[str]

    @classmethod
    def create(
        cls, rule_id: str, pattern: str, replacement: str, modes: set[str]
    ) -> "RewriteRule":
        return cls(rule_id, re.compile(pattern, flags=re.IGNORECASE), replacement, frozenset(modes))


class LanguagePack:
    code: str
    rules: tuple[RewriteRule, ...]

    def __init__(self, code: str, rules: tuple[RewriteRule, ...]) -> None:
        self.code = code
        self.rules = rules


_REGISTRY: dict[str, LanguagePack] = {}


def register(pack: LanguagePack) -> None:
    _REGISTRY[pack.code.lower()] = pack


def get_pack(language: str) -> LanguagePack | None:
    return _REGISTRY.get(language.lower().split("-")[0])
