import pytest

from rephrasex import (
    AdaptationOptions,
    ContentRights,
    RightsRequiredError,
    adapt_text,
)
from rephrasex.language_detection import detect_language_hint


def test_simple_mode_applies_explainable_rules():
    result = adapt_text(
        "The team made use of the tool in order to improve the workflow.",
        rights=ContentRights.OWNED,
        options=AdaptationOptions(mode="simple"),
    )
    assert result.text == "The team used the tool to improve the workflow."
    assert "en.made-use-of" in result.applied_rules
    assert "en.in-order-to" in result.applied_rules


def test_adaptation_is_deterministic():
    kwargs = {
        "rights": "licensed",
        "options": AdaptationOptions(mode="concise"),
    }
    text = "Due to the fact that the team has the ability to help, it made use of tools."
    assert adapt_text(text, **kwargs).text == adapt_text(text, **kwargs).text


@pytest.mark.parametrize("rights", [ContentRights.UNKNOWN, ContentRights.RESEARCH_ONLY])
def test_full_text_requires_sufficient_rights(rights):
    with pytest.raises(RightsRequiredError):
        adapt_text("An article.", rights=rights)


def test_markdown_structure_is_preserved():
    source = "# Heading\n\nUse the tool in order to continue.\n\n> in order to preserve quote\n\n```text\nin order to preserve code\n```\n"
    result = adapt_text(source, rights="owned", options=AdaptationOptions(mode="simple"))
    assert result.text.startswith("# Heading\n\nUse the tool to continue.")
    assert "> in order to preserve quote" in result.text
    assert "in order to preserve code" in result.text


def test_unsupported_language_is_returned_unchanged():
    source = "यह एक उदाहरण है।"
    result = adapt_text(source, rights="owned", options=AdaptationOptions(language="hi"))
    assert result.text == source
    assert result.applied_rules == ()


def test_script_hinting_is_not_neural():
    assert detect_language_hint("नमस्ते दुनिया") == "hi"
    assert detect_language_hint("Hello world") == "en"
