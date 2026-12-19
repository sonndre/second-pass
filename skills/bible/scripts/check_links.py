"""Check navigation in a dedicated Markdown directory. Requires Python 3.10+."""

import argparse
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


INLINE = re.compile(
    r'''(!?)\[[^\]]*\]\(\s*(?:<([^>]+)>|((?:[^\s()]|\([^\s()]*\))+))'''
    r'''(?:\s+(?:"[^"]*"|'[^']*'))?\s*\)'''
)


def links(text):
    """Read ordinary inline links outside fenced code and inline code spans."""
    fence = None
    prose = []
    for line in text.splitlines():
        stripped = line.lstrip()
        if fence:
            if stripped.startswith(fence) and not stripped.rstrip().strip(fence[0]):
                fence = None
            continue
        marker = re.match(r"^(`{3,}|~{3,})", stripped)
        if marker:
            fence = marker[1]
            continue
        prose.append(re.sub(r"\x60+[^\x60]+\x60+", "", line))
    visible = re.sub(r"<!--.*?(?:-->|\Z)", "", "\n".join(prose), flags=re.DOTALL)
    for match in INLINE.finditer(visible):
        yield bool(match[1]), match[2] or match[3]


def check(index):
    root = index.parent
    pages = {file for file in root.rglob("*.md") if file.is_file() and file.resolve().is_relative_to(root)}
    edges = {file: set() for file in pages}
    problems = []
    for page in sorted(pages):
        for image, link in links(page.read_text(encoding="utf-8-sig")):
            url = urlsplit(link)
            if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
                continue
            target = (page.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(root):
                continue
            if not target.is_file():
                problems.append(f"{page.relative_to(root)} -> missing {link}")
            elif not image and target in pages:
                edges[page].add(target)
    visited = set()
    pending = [index]
    while pending:
        page = pending.pop()
        if page not in visited:
            visited.add(page)
            pending.extend(edges[page])
    for page in sorted(pages - visited):
        problems.append(f"unreachable from {index.name}: {page.relative_to(root)}")
    return len(pages), problems


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Checks inline relative file links within the tree. Skips external paths, URLs, anchors and reference-style links.",
    )
    parser.add_argument("index", type=Path)
    args = parser.parse_args()
    index = args.index.resolve()
    if not index.is_file() or index.suffix != ".md":
        parser.error("provide an existing .md index")
    try:
        count, problems = check(index)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    for problem in problems:
        print(problem)
    print(f"{count} Markdown pages, {len(problems)} navigation issues")
    raise SystemExit(int(bool(problems)))
