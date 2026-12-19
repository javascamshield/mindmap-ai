"""AI mode: use Claude to build a high-quality hierarchical mind map."""
from __future__ import annotations
import json
import os
import re

MODEL = os.getenv("MINDMAP_MODEL", "claude-sonnet-5-5")
MAX_CHARS = 90_000

PROMPT = """You are an expert at organizing information into mind maps.
Read the text below and produce a mind map as JSON ONLY (no prose, no code fences).

Schema: {{"title": "central topic", "children": [{{"title": "...", "children": [...]}}]}}

Rules:
- Central topic: 2-6 words capturing the whole document.
- 4-8 main branches, each a major theme or section.
- Each branch has 2-5 sub-nodes; add a third level only where it clarifies.
- Node titles are short phrases (max ~10 words), not full sentences.
- Keep the document's logical order. Merge duplicates. Include key facts, definitions, numbers.
- Max depth: {depth} levels below the root.

TEXT:
{text}
"""


def _parse(raw: str) -> dict:
    raw = raw.strip()
    raw = re.sub(r"^```(?:json)?|```$", "", raw, flags=re.M).strip()
    start, end = raw.find("{"), raw.rfind("}")
    return json.loads(raw[start:end + 1])


def build_tree(text: str, depth: int = 3, api_key: str | None = None) -> dict:
    import anthropic
    key = api_key or os.getenv("ANTHROPIC_API_KEY")
    if not key:
        raise RuntimeError("ANTHROPIC_API_KEY is not set.")
    client = anthropic.Anthropic(api_key=key)
    msg = client.messages.create(
        model=MODEL,
        max_tokens=4000,
        messages=[{"role": "user", "content": PROMPT.format(text=text[:MAX_CHARS], depth=depth)}],
    )
    out = "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")
    return _parse(out)
