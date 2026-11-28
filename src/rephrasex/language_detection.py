"""Small script-based language hinting; not a statistical language model."""

import unicodedata


def detect_language_hint(text: str) -> str:
    counts: dict[str, int] = {}
    for char in text:
        if not char.isalpha():
            continue
        name = unicodedata.name(char, "")
        for marker, code in (
            ("DEVANAGARI", "hi"),
            ("ARABIC", "ar"),
            ("CYRILLIC", "ru"),
            ("HIRAGANA", "ja"),
            ("KATAKANA", "ja"),
            ("CJK", "zh"),
            ("HANGUL", "ko"),
        ):
            if marker in name:
                counts[code] = counts.get(code, 0) + 1
                break
        else:
            if "LATIN" in name:
                counts["en"] = counts.get("en", 0) + 1
    if not counts:
        return "und"
    return max(counts.items(), key=lambda item: item[1])[0]
