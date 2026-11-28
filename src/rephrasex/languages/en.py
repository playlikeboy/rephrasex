"""Conservative English phrase rules. Every rule is explicit and auditable."""

from .base import LanguagePack, RewriteRule, register

_ALL = {"standard", "simple", "formal", "concise"}
_RULES = (
    RewriteRule.create("en.in-order-to", r"\bin order to\b", "to", {"standard", "simple", "concise"}),
    RewriteRule.create("en.due-to-the-fact-that", r"\bdue to the fact that\b", "because", {"standard", "simple", "concise"}),
    RewriteRule.create("en.made-use-of", r"\bmade use of\b", "used", {"standard", "simple", "concise"}),
    RewriteRule.create("en.make-use-of", r"\bmake use of\b", "use", {"standard", "simple", "concise"}),
    RewriteRule.create("en.has-the-ability-to", r"\bhas the ability to\b", "can", {"standard", "simple", "concise"}),
    RewriteRule.create("en.a-large-number-of", r"\ba large number of\b", "many", {"simple", "concise"}),
    RewriteRule.create("en.at-this-point-in-time", r"\bat this point in time\b", "now", {"simple", "concise"}),
    RewriteRule.create("en.in-the-event-that", r"\bin the event that\b", "if", {"simple", "concise"}),
    RewriteRule.create("en.helps", r"\bhelps\b", "supports", {"formal"}),
    RewriteRule.create("en.helped", r"\bhelped\b", "supported", {"formal"}),
    RewriteRule.create("en.get-started", r"\bget started\b", "begin", {"formal"}),
)

PACK = LanguagePack("en", _RULES)
register(PACK)
