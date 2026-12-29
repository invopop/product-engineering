#!/usr/bin/env python3
"""Deterministic checks for the handbook wiki.

Checks: broken relative links, orphan pages, pages unreachable from
README.md, slug format, H1 on line 1, lede paragraph after the H1, and the
previous/next footer of every page listed in the README.md index, that
the map in SKILL.md lists the same pages as that index, that no Markdown
file in the repo is hard-wrapped, and that no file holds sensitive content a
pattern can catch (the repo is public; see "What stays out" in CLAUDE.md).
Exits 1 if any problem is found.

With --fix, rewrites the previous/next footers to match the index first.
"""
import os
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
SKILL = ROOT / "SKILL.md"
# Every other Markdown file in the root is a page.
NOT_PAGES = {"README.md", "CLAUDE.md", "SKILL.md", "log.md"}

LINK_RE = re.compile(r'(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*\.md$")
INDEX_RE = re.compile(r"^\s*- \[[^\]]*\]\(([^)\s]+\.md)\)\s*$", re.M)
FOOTER_RE = re.compile(r"\n+---\n+(?:\[←(?: |&emsp;|&ensp;)Previous: |\[Next: )[^\n]*\n*\Z")
FOOTER_GAP = "&ensp;|&ensp;"
BLOCK_RE = re.compile(r"^(#{1,6}\s|[-*+]\s|\d+[.)]\s|>|\||```|~~~|---\s*$|<|\[[^\]]*\]:\s)")


SENSITIVE = {
    "possible credential": re.compile(
        r"-----BEGIN [A-Z ]*PRIVATE KEY-----"
        r"|\b(?:sk|rk|pk)[-_](?:live|test|ant|proj)[-_][\w-]{10,}"
        r"|\bgh[pousr]_\w{20,}|\bgithub_pat_\w{20,}|\bxox[a-z]-[\w-]{10,}"
        r"|\b(?:AKIA|ASIA)[A-Z0-9]{16}\b|\bAIza[\w-]{30,}"
        r"|\blin_(?:api|oauth)_\w{10,}|\bntn_\w{20,}"
        r"|\beyJ[\w-]{10,}\.eyJ[\w-]{10,}"
    ),
    "email address": re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}\b", re.I),
    "link into a private tool": re.compile(
        r"https?://(?:[\w-]+\.)*(?:linear\.app|notion\.(?:so|com|site)|slack\.com"
        r"|granola\.ai|usepylon\.com|(?:docs|drive|meet)\.google\.com)/[^\s)>\"'`]*",
        re.I,
    ),
}
# Matches a person has reviewed and accepted as public. Add one only when the
# user agrees to it.
REVIEWED = {
    "git@github.com",
    "noreply@anthropic.com",
    "https://linear.app/invopop/initiative/ask-cd57f6876597",
    "https://linear.app/invopop/initiative/admin-56d4092677ad",
    "https://linear.app/invopop/initiative/billing-b3079b0cfd81",
    "https://app.notion.com/p/0ad1d845c0024f12ba3bfcc37c05e94a",
}


def committable_files():
    """Files git tracks or would add."""
    result = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT, capture_output=True, check=True,
    )
    names = result.stdout.decode("utf-8").split("\0")
    return sorted({ROOT / n for n in names if n and (ROOT / n).is_file()})


def sensitive_content():
    """Problems by file and line; the match itself is never printed."""
    for path in committable_files():
        if rel(path).startswith((".briefs/", "briefs/")):
            yield f"brief in the repo (briefs are never committed): {rel(path)}"
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for n, line in enumerate(text.split("\n"), 1):
            for kind, pattern in SENSITIVE.items():
                if any(m.group(0) not in REVIEWED for m in pattern.finditer(line)):
                    yield f"{kind} (this repo is public): {rel(path)}:{n}"


def wiki_pages():
    return sorted(p for p in ROOT.glob("*.md") if p.name not in NOT_PAGES)


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def local_links(path: Path):
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    for match in LINK_RE.finditer(text):
        target = match.group(1)
        if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
            continue
        target = target.split("#", 1)[0]
        if target:
            yield (path.parent / target).resolve()


def hard_wraps(path: Path):
    """Line numbers where a paragraph or list item continues on a new line."""
    lines = path.read_text(encoding="utf-8").split("\n")
    start, fence = 0, False
    if lines and lines[0] == "---" and "---" in lines[1:]:
        start = lines.index("---", 1) + 1
    for n in range(start + 1, len(lines)):
        prev, line = lines[n - 1].strip(), lines[n].strip()
        if prev.startswith(("```", "~~~")):
            fence = not fence
        if fence or not prev or not line or n - 1 < start:
            continue
        if BLOCK_RE.match(line) or prev.startswith(("#", "|", "---", "<")):
            continue
        if lines[n - 1].endswith(("  ", "\\")):
            continue
        yield n + 1


def index_order():
    """README.md, then the pages in the order its index lists them."""
    text = re.sub(r"<!--.*?-->", "", README.read_text(encoding="utf-8"), flags=re.S)
    order = [README]
    for name in INDEX_RE.findall(text):
        page = ROOT / name
        if page.exists() and page not in order:
            order.append(page)
    return order


def title(page: Path) -> str:
    return page.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()


def with_footer(page: Path, order) -> str:
    """The page's text with the previous/next footer the index calls for."""
    body = FOOTER_RE.sub("", page.read_text(encoding="utf-8")).rstrip("\n")
    if page not in order:
        return body + "\n"
    i = order.index(page)

    def href(target: Path) -> str:
        return os.path.relpath(target, page.parent)

    parts = []
    if i > 0:
        parts.append(f"[←&ensp;Previous: {title(order[i - 1])}]({href(order[i - 1])})")
    if i < len(order) - 1:
        parts.append(f"[Next: {title(order[i + 1])}&ensp;→]({href(order[i + 1])})")
    if not parts:
        return body + "\n"
    return f"{body}\n\n---\n\n{FOOTER_GAP.join(parts)}\n"


def main() -> int:
    problems = []
    order = index_order()
    for page in [README] + wiki_pages():
        text = page.read_text(encoding="utf-8")
        if not text.startswith("# "):
            continue
        expected = with_footer(page, order)
        if text == expected:
            continue
        if "--fix" in sys.argv[1:]:
            page.write_text(expected, encoding="utf-8")
            print(f"fixed footer: {rel(page)}")
        else:
            problems.append(
                f"previous/next footer out of date (run with --fix): {rel(page)}"
            )

    pages = wiki_pages()
    sources = [README] + pages
    graph = {}
    inbound = defaultdict(set)

    for src in sources:
        targets = set()
        for target in local_links(src):
            if not target.exists():
                problems.append(f"broken link: {rel(src)} -> {rel(target)}")
                continue
            targets.add(target)
            if target != src.resolve():
                inbound[target].add(src.resolve())
        graph[src.resolve()] = targets

    for page in pages:
        lines = page.read_text(encoding="utf-8").splitlines()
        if not SLUG_RE.match(page.name):
            problems.append(f"bad slug (lowercase kebab-case only): {rel(page)}")
        if not lines or not lines[0].startswith("# "):
            problems.append(f"missing H1 on line 1: {rel(page)}")
        body = [line for line in lines[1:] if line.strip()]
        if not body or body[0].startswith("#"):
            problems.append(f"missing lede paragraph after the H1: {rel(page)}")
        if page.resolve() not in inbound:
            problems.append(f"orphan (nothing links to it): {rel(page)}")

    reachable = set()
    stack = [README.resolve()]
    while stack:
        node = stack.pop()
        if node in reachable:
            continue
        reachable.add(node)
        stack.extend(graph.get(node, ()))
    for page in pages:
        if page.resolve() not in reachable:
            problems.append(f"unreachable from README.md: {rel(page)}")

    if SKILL.exists():
        mapped = set(re.findall(r"^- `([a-z0-9-]+\.md)`:", SKILL.read_text(encoding="utf-8"), re.M))
        indexed = {page.name for page in order[1:]}
        for name in sorted(indexed - mapped):
            problems.append(f"index page missing from the map in {rel(SKILL)}: {name}")
        for name in sorted(mapped - indexed):
            problems.append(f"map in {rel(SKILL)} lists a page not in the index: {name}")

    tracked = [ROOT / name for name in ("README.md", "SKILL.md", "CLAUDE.md", "log.md")]
    tracked += pages + sorted((ROOT / ".claude").rglob("*.md"))
    for path in tracked:
        if path.exists():
            for n in hard_wraps(path):
                problems.append(f"hard-wrapped line (join it to the line above): {rel(path)}:{n}")

    problems.extend(sensitive_content())

    if problems:
        print("\n".join(sorted(problems)))
        print(f"\n{len(problems)} problem(s) across {len(pages)} page(s).")
        return 1
    print(f"OK: {len(pages)} page(s), no problems.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
