"""Offline mind-map builder: no API key needed.

Pipeline: find sections (headings or sequential chunks) -> rank sentences by
word importance -> label branches with headings/keywords -> build a tree.
"""
from __future__ import annotations
import math
import re
from collections import Counter

STOP = set("""a about above after again all also am an and any are as at be because been before being
below between both but by can could did do does doing down during each few for from further had has have
having he her here hers him his how i if in into is it its itself just me more most my no nor not now of
off on once only or other our out over own same she should so some such than that the their them then
there these they this those through to too under until up very was we were what when where which while who
whom why will with would you your et al fig figure table also may might one two use used using based""".split())

WORD = re.compile(r"[A-Za-z][A-Za-z\-']{2,}")


def tokens(s: str):
    return [w.lower() for w in WORD.findall(s) if w.lower() not in STOP]


def split_sentences(text: str):
    text = re.sub(r"\s*\n\s*", " ", text)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])", text)
    return [p.strip() for p in parts if len(p.strip()) > 25]


def is_heading(line: str) -> bool:
    l = line.strip()
    if not l or len(l) > 70 or len(l.split()) > 9:
        return False
    if l.endswith((".", ",", ";")):
        return False
    if re.match(r"^(#{1,4}\s+|\d+(\.\d+)*[.)]?\s+[A-Za-z]|[IVX]+\.\s+[A-Z])", l):
        return True
    letters = [c for c in l if c.isalpha()]
    if len(letters) >= 4 and l.upper() == l:
        return True
    words = l.split()
    caps = sum(1 for w in words if w[:1].isupper())
    return len(words) >= 1 and caps == len(words) and len(words) <= 6 and len(l) > 3


def strip_heading(l: str) -> str:
    l = re.sub(r"^#{1,4}\s+", "", l.strip())
    l = re.sub(r"^(\d+(\.\d+)*[.)]?|[IVX]+\.)\s+", "", l)
    return l.strip().title() if l.isupper() else l.strip()


def sections(text: str, max_sections: int = 8):
    lines = text.split("\n")
    secs, cur_title, cur = [], None, []
    for ln in lines:
        if is_heading(ln) and len(ln.strip()) > 2:
            if cur and " ".join(cur).strip():
                secs.append((cur_title, " ".join(cur)))
            cur_title, cur = strip_heading(ln), []
        else:
            cur.append(ln)
    if cur and " ".join(cur).strip():
        secs.append((cur_title, " ".join(cur)))

    secs = [(t, b) for t, b in secs if len(b.split()) >= 15]
    if len(secs) >= 2:
        # merge smallest neighbours if too many
        while len(secs) > max_sections:
            i = min(range(len(secs) - 1), key=lambda k: len(secs[k][1]) + len(secs[k + 1][1]))
            t = secs[i][0] or secs[i + 1][0]
            secs[i:i + 2] = [(t, secs[i][1] + " " + secs[i + 1][1])]
        return secs

    # no headings: sequential chunks
    sents = split_sentences(text)
    if not sents:
        return [(None, text)]
    k = max(2, min(max_sections, round(math.sqrt(len(sents) / 2)) or 2))
    size = math.ceil(len(sents) / k)
    return [(None, " ".join(sents[i:i + size])) for i in range(0, len(sents), size)]


def top_keywords(words, idf, n=3):
    tf = Counter(words)
    scored = {w: c * idf.get(w, 1.0) for w, c in tf.items()}
    return [w for w, _ in sorted(scored.items(), key=lambda x: -x[1])[:n]]


def shorten(s: str, limit=80):
    s = re.sub(r"\s+", " ", s).strip().rstrip(".")
    s = re.sub(r"\s*\([^)]{0,60}\)", "", s)
    if len(s) <= limit:
        return s
    cut = s[:limit].rsplit(" ", 1)[0]
    return cut + "…"


def build_tree(text: str, title: str | None = None, max_branches: int = 7, per_branch: int = 3) -> dict:
    secs = sections(text, max_branches)
    first = next((l for l in text.split("\n") if l.strip()), "")
    if title is None and is_heading(first) and len(secs) > 1 and secs[0][0] and strip_heading(first) == secs[0][0]:
        title = secs[0][0]
        secs[0] = ("Overview", secs[0][1])
    all_sents = split_sentences(text) or [text]
    # document-level word stats
    doc_tokens = [tokens(s) for s in all_sents]
    df = Counter(w for ts in doc_tokens for w in set(ts))
    N = max(1, len(all_sents))
    idf = {w: math.log((N + 1) / (c + 0.5)) + 1 for w, c in df.items()}
    freq = Counter(w for ts in doc_tokens for w in ts)

    root_title = title or " / ".join(w.title() for w in top_keywords(list(freq.elements()), idf, 3)) or "Mind Map"

    root = {"title": root_title, "children": []}
    for sec_title, body in secs:
        sents = split_sentences(body)
        if not sents:
            continue
        scored = []
        for i, s in enumerate(sents):
            ts = tokens(s)
            if not ts:
                continue
            sc = sum(freq[w] * idf.get(w, 1) for w in ts) / (len(ts) ** 0.7)
            if i == 0:
                sc *= 1.15
            scored.append((sc, i, s))
        top = sorted(sorted(scored, reverse=True)[:per_branch], key=lambda x: x[1])
        label = sec_title or " & ".join(w.title() for w in top_keywords(tokens(body), idf, 2))
        branch = {"title": shorten(label, 40), "children": []}
        for _, _, s in top:
            kws = top_keywords(tokens(s), idf, 2)
            node = {"title": shorten(s, 85)}
            branch["children"].append(node)
        root["children"].append(branch)
    return root
