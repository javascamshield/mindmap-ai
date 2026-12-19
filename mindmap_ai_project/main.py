"""CLI:  python main.py notes.pdf  [--mode auto|ai|offline] [--out outputs]"""
import argparse
from pathlib import Path
from mindmap_ai.extract import read_path, clean_text
from mindmap_ai.pipeline import generate_mindmap
from mindmap_ai import export


def main():
    ap = argparse.ArgumentParser(description="MindMap AI: turn a PDF/notes file into a mind map")
    ap.add_argument("input", help="path to .pdf / .txt / .md, or '-' to type notes via stdin")
    ap.add_argument("--mode", choices=["auto", "ai", "offline"], default="auto")
    ap.add_argument("--title", default=None)
    ap.add_argument("--out", default="outputs")
    a = ap.parse_args()

    if a.input == "-":
        import sys
        text = clean_text(sys.stdin.read()); name = "notes"
    else:
        text = read_path(a.input); name = Path(a.input).stem

    tree, used = generate_mindmap(text, mode=a.mode, title=a.title)
    out = Path(a.out); out.mkdir(exist_ok=True)
    (out / f"{name}.html").write_text(export.to_html(tree), encoding="utf-8")
    (out / f"{name}.md").write_text(export.to_markdown(tree), encoding="utf-8")
    (out / f"{name}.json").write_text(export.to_json(tree), encoding="utf-8")
    print(f"Done ({used} mode). Open {out / (name + '.html')} in your browser.")


if __name__ == "__main__":
    main()
