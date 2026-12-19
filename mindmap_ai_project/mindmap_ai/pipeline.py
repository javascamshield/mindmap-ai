from __future__ import annotations
from . import offline, llm


def generate_mindmap(text: str, mode: str = "auto", title: str | None = None,
                     api_key: str | None = None, depth: int = 3) -> tuple[dict, str]:
    """Return (tree, mode_used). mode: 'auto' | 'ai' | 'offline'."""
    import os
    text = text.strip()
    if not text:
        raise ValueError("Nothing to map: the input is empty.")
    has_key = bool(api_key or os.getenv("ANTHROPIC_API_KEY"))
    if mode == "ai" or (mode == "auto" and has_key):
        try:
            tree = llm.build_tree(text, depth=depth, api_key=api_key)
            if title:
                tree["title"] = title
            return tree, "ai"
        except Exception as e:
            if mode == "ai":
                raise
            print(f"[warn] AI mode failed ({e}); falling back to offline mode.")
    return offline.build_tree(text, title=title), "offline"
