"""Check every verbatim quote in sources/*/findings-*.md against its saved source text.

Copy into <series>/sources/ and run: python3 check_quotes.py
A quote passes if, after normalizing whitespace, quote marks, dashes, markdown and
case, it (or each '...'-separated fragment) appears in the named source file(s).
Findings tables need a header with a 'verbatim'/'quote' column and a 'file' column.
"""
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"[\u2018\u2019\u201a\u201b\u2032`]", "'", s)
    s = re.sub(r"[\u201c\u201d\u201e\u201f\u2033]", '"', s)
    s = re.sub(r"[\u2010-\u2015]", "-", s)
    s = s.replace("\\*", "*").replace("\\_", "_").replace("\\|", "|")
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[*_]{1,2}", "", s)
    s = re.sub(r"-\s*\n\s*", "", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


def split_row(line: str):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def main() -> int:
    total = bad = 0
    for findings in sorted(ROOT.glob("*/findings-*.md")):
        d, header, cache = findings.parent, None, {}
        for line in findings.read_text().splitlines():
            if not line.startswith("|"):
                header = None
                continue
            cells = split_row(line)
            if header is None:
                header = [c.lower() for c in cells]
                continue
            if set("".join(cells)) <= set("-: "):
                continue
            try:
                qi = next(i for i, h in enumerate(header) if "verbatim" in h or h == "quote")
                fi = next(i for i, h in enumerate(header) if "file" in h)
            except StopIteration:
                continue
            if len(cells) <= max(qi, fi):
                continue
            quote, fcell = cells[qi], cells[fi]
            files = re.findall(r"[\w.\-]+\.txt", fcell) or [
                f.strip(" `") + ".txt" for f in re.split(r"[,;]| \+ ", fcell) if f.strip(" `")
            ]
            texts = []
            for f in files:
                p = d / f.strip("`")
                if p.exists():
                    cache.setdefault(p, norm(p.read_text(errors="ignore")))
                    texts.append(cache[p])
            frags = [norm(x).strip(' "\'') for x in re.split(r"\.\.\.|\u2026|\[\.\.\.\]", quote.strip('"\u201c\u201d '))]
            frags = [f for f in frags if len(f) > 12]
            if not frags:
                continue
            total += 1
            if not (texts and all(any(fr in t for t in texts) for fr in frags)):
                bad += 1
                print(f"MISS {d.name}: [{cells[0]}] files={files} :: {quote[:110]}")
    print(f"checked {total} quotes, {bad} not found verbatim")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
