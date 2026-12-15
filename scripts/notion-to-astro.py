#!/usr/bin/env python3
"""Convert a Notion "Markdown & CSV" export page into an Astro blog post.

Usage: convert.py <notion-md-file> <repo-root> [--slug SLUG]
Writes src/content/blog/<slug>.md and copies images into
src/content/blog/assets/<slug>/. Prints the slug on success.
"""
import argparse
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

PROP_KEYS = ("태그", "게시일", "생성 일시", "생성일", "최종 편집 일시", "GitHub 링크")
KO_DATE = re.compile(r"(\d{4})년 (\d{1,2})월 (\d{1,2})일")
IMG = re.compile(r"!\[([^\]]*)\]\(((?:[^()\s]|\([^()\s]*\))+)\)")
MD_LINK = re.compile(r"(?<!!)\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+?\.md)\)")
NOTION_ID = re.compile(r"\s[0-9a-f]{32}$")


def make_slug(title: str) -> str:
    s = unicodedata.normalize("NFC", title).lower()
    s = re.sub(r"[\[\]\(\)\{\}<>:;,.!?'\"`~@#$%^&*=+|\\/’“”—]", " ", s)
    s = re.sub(r"\s+", "-", s.strip())
    return re.sub(r"-{2,}", "-", s).strip("-")


def parse_date(value: str):
    m = KO_DATE.search(value or "")
    if not m:
        return None
    y, mo, d = m.groups()
    return f"{y}-{int(mo):02d}-{int(d):02d}"


def split_header(lines):
    """Return title, props dict, body lines (header = H1 + property lines)."""
    title = lines[0][2:].strip() if lines and lines[0].startswith("# ") else ""
    props, i = {}, 1
    while i < len(lines) and not lines[i].strip():
        i += 1
    while i < len(lines):
        m = re.match(r"^([^:]+): (.*)$", lines[i])
        if m and m.group(1) in PROP_KEYS:
            props[m.group(1)] = m.group(2).strip()
            i += 1
        else:
            break
    return title, props, lines[i:]


def strip_oopy_blocks(text: str) -> str:
    # oopy config code block, e.g. ```yaml\nfloatFirstTOC: right\n```
    text = re.sub(r"```ya?ml\n(?:floatFirstTOC|tocFloat)[^\n]*\n```\n?", "", text)
    return text


def convert_asides(text: str) -> str:
    def repl(m):
        inner = m.group(1).strip("\n")
        lines = [ln for ln in inner.split("\n")]
        # drop a lone emoji icon line at the top
        if lines and len(lines[0].strip()) <= 2 and lines[0].strip():
            icon = lines.pop(0).strip()
        else:
            icon = ""
        while lines and not lines[0].strip():
            lines.pop(0)
        out = [f"> {icon} " + lines[0] if icon and lines else ("> " + lines[0] if lines else ">")]
        out += [("> " + ln) if ln.strip() else ">" for ln in lines[1:]]
        return "\n".join(out) + "\n"

    return re.sub(r"<aside>\n?(.*?)</aside>", repl, text, flags=re.S)


def first_paragraph(body: str, limit: int = 120) -> str:
    in_code = False
    for raw in body.split("\n"):
        ln = raw.strip()
        if ln.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not ln or ln.startswith(("#", "!", "|", "<", "---", ">")):
            continue
        ln = re.sub(r"^[>\-*\d.\s]+", "", ln)
        ln = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", ln)
        ln = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", ln)
        ln = re.sub(r"[*_`~]", "", ln).strip()
        ln = re.sub(r"^[^\w가-힣\"“(]+", "", ln).strip()
        if len(ln) < 10 or re.match(r"^https?://\S+$", ln) or ln.endswith(":"):
            continue
        return ln if len(ln) <= limit else ln[: limit - 1].rstrip() + "…"
    return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("repo")
    ap.add_argument("--slug")
    ap.add_argument("--linkmap", help="JSON file: notion page id -> slug")
    a = ap.parse_args()

    src = Path(a.src)
    repo = Path(a.repo)
    lines = src.read_text(encoding="utf-8").split("\n")
    title, props, body_lines = split_header(lines)
    slug = a.slug or make_slug(title)

    body = "\n".join(body_lines).strip("\n") + "\n"
    body = strip_oopy_blocks(body)
    body = convert_asides(body)
    # Notion exports a stray "> " line after quotes
    body = re.sub(r"\n> ?\n(?!>)", "\n\n", body)

    # images -> copy into assets/<slug>/
    asset_dir = repo / "src/content/blog/assets" / slug
    counter = {"n": 0}

    def img(m):
        alt, target = m.group(1), m.group(2)
        if re.match(r"https?://", target):
            return m.group(0)
        path = src.parent / unquote(target)
        if not path.exists():
            print(f"WARN missing image: {path}", file=sys.stderr)
            return m.group(0)
        counter["n"] += 1
        name = f"image-{counter['n']:02d}{path.suffix.lower()}"
        asset_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, asset_dir / name)
        alt = "" if alt.lower() in ("image.png", "image") or re.match(r"image( \d+)?\.\w+$", alt) else alt
        return f"![{alt}](./assets/{slug}/{name})"

    body = IMG.sub(img, body)

    # links to other Notion pages: keep text only (mapped in bulk run)
    unresolved = []
    linkmap = json.loads(Path(a.linkmap).read_text()) if a.linkmap else {}

    def link(m):
        target = unquote(m.group(2))
        pid = re.search(r"([0-9a-f]{32})\.md$", target)
        if pid and pid.group(1) in linkmap:
            return f"[{m.group(1)}](/writing/{linkmap[pid.group(1)]}/)"
        unresolved.append(target)
        return m.group(1)

    body = MD_LINK.sub(link, body)
    # soft line breaks inside list items: Notion exports them as a
    # whitespace-only line + indented text; join with a hard break instead
    body = re.sub(
        r"(\n( *)(?:[-*+]|\d+\.) [^\n]+)\n[ \t]+\n(\2 {2,})(?![-*+] |\d+\. |```)",
        lambda m: m.group(1) + "\\\n" + m.group(3),
        body,
    )
    body = re.sub(r"\n{3,}", "\n\n", body)

    pub = parse_date(props.get("게시일", "")) or parse_date(
        props.get("생성 일시", props.get("생성일", ""))
    ) or parse_date(props.get("최종 편집 일시", ""))
    if not pub:
        sys.exit(f"no date for {src}")
    tags = [t.strip() for t in props.get("태그", "").split(",") if t.strip()]
    desc = first_paragraph(body) or title

    fm = [
        "---",
        f"title: {json.dumps(title, ensure_ascii=False)}",
        f"description: {json.dumps(desc, ensure_ascii=False)}",
        f"pubDate: '{pub}'",
        f"tags: {json.dumps(tags, ensure_ascii=False)}",
        "---",
        "",
    ]
    out = repo / "src/content/blog" / f"{slug}.md"
    out.write_text("\n".join(fm) + body, encoding="utf-8")
    for u in unresolved:
        print(f"NOTE unlinked page ref: {u}", file=sys.stderr)
    print(slug)


if __name__ == "__main__":
    main()
