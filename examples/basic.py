from rephrasex import AdaptationOptions, ContentRights, adapt_text

article_excerpt = "The team made use of the tool in order to improve the workflow."

result = adapt_text(
    article_excerpt,
    rights=ContentRights.OWNED,
    options=AdaptationOptions(mode="simple", language="en"),
    source_url="https://example.com/owned-article",
    attribution="Original content by Example Team",
)

print(result.text)
print("Rules:", ", ".join(result.applied_rules))
