#!/usr/bin/env python3
"""Convert the Notion "Project" category (pages + nested sub-pages) into the
Astro `project` collection: src/content/project/<project>/index.md and
src/content/project/<project>/<sub>/.../index.md.

Inline databases (exported as links to .csv) are rendered as Markdown tables;
a row whose page has real content links to that sub-page.

Usage: project_convert.py <export Project dir> <repo root>
"""
import csv
import json
import os
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).parent))
import importlib.util as _u
_s = _u.spec_from_file_location("C", Path(__file__).with_name("notion-to-astro.py"))
C = _u.module_from_spec(_s)
_s.loader.exec_module(C)

ID_RE = re.compile(r"\s([0-9a-f]{32})(?:_all)?\.(md|csv)$")
CSV_LINK = re.compile(r"(?<!!)\[([^\]]*)\]\(((?:[^()\s]|\([^()\s]*\))+?\.csv)\)")
MD_LINK = C.MD_LINK


def glob_escape(s: str) -> str:
    return re.sub(r"([\[\]*?])", r"[\1]", s)


def strip_id(name: str) -> str:
    return re.sub(r"\s[0-9a-f]{32}$", "", name)


def body_of(path: Path):
    lines = path.read_text(encoding="utf-8").split("\n")
    return C.split_header(lines)


def has_content(path: Path) -> bool:
    lines = path.read_text(encoding="utf-8").split("\n")[1:]
    rest = [l for l in lines if l.strip() and not re.match(r"^[^:\n]{1,40}: ", l)]
    return bool(rest)


def main():
    src_root = Path(sys.argv[1])
    repo = Path(sys.argv[2])
    out_root = repo / "src/content/project"

    # 1. collect every page and give it a route
    routes = {}  # md path -> route (relative, e.g. "miniblog/1일차")
    by_id = {}
    for top in sorted(src_root.glob("*.md")):
        title, _, _ = body_of(top)
        top_slug = C.make_slug(title)
        routes[top] = top_slug
        sub_dir = top.with_name(strip_id(top.stem))
        if sub_dir.is_dir():
            for p in sorted(sub_dir.rglob("*.md")):
                if not has_content(p):
                    continue  # property-only DB rows: shown in tables only
                rel = p.relative_to(sub_dir)
                parts, cur = [], sub_dir
                for x in rel.parent.parts:
                    # keep a folder only when it belongs to a page, not a database
                    if list(cur.glob(f"{glob_escape(x)} *.md")):
                        parts.append(C.make_slug(strip_id(x)))
                    cur = cur / x
                t, _, _ = body_of(p)
                parts.append(C.make_slug(t))
                routes[p] = "/".join([top_slug] + parts)
    for p, r in routes.items():
        m = ID_RE.search(p.name)
        if m:
            by_id[m.group(1)] = r

    if out_root.exists():
        shutil.rmtree(out_root)

    # 2. convert each page
    for src, route in routes.items():
        title, props, body_lines = body_of(src)
        body = "\n".join(body_lines).strip("\n") + "\n"
        body = C.strip_oopy_blocks(body)
        body = C.convert_asides(body)
        body = re.sub(r"\n> ?\n(?!>)", "\n\n", body)
        body = re.sub(
            r"(\n( *)(?:[-*+]|\d+\.) [^\n]+)\n[ \t]+\n(\2 {2,})(?![-*+] |\d+\. |```)",
            lambda m: m.group(1) + "\\\n" + m.group(3),
            body,
        )

        out_dir = out_root / route
        out_dir.mkdir(parents=True, exist_ok=True)
        n = {"i": 0}

        def img(m):
            alt, target = m.group(1), m.group(2)
            if re.match(r"https?://", target):
                return m.group(0)
            p = src.parent / unquote(target)
            if not p.exists():
                print(f"WARN missing image {p}", file=sys.stderr)
                return m.group(0)
            n["i"] += 1
            name = f"image-{n['i']:02d}{p.suffix.lower()}"
            shutil.copyfile(p, out_dir / name)
            alt = "" if re.match(r"image( \d+)?\.\w+$", alt) else alt
            return f"![{alt}](./{name})"

        body = C.IMG.sub(img, body)

        def csv_table(m):
            label, target = m.group(1), unquote(m.group(2))
            p = src.parent / target
            if not p.exists():
                return label
            rows = list(csv.reader(p.read_text(encoding="utf-8-sig").splitlines()))
            if not rows:
                return ""
            head, data = rows[0], rows[1:]
            row_dir = p.with_name(strip_id(p.stem.replace("_all", "")))
            pages = {}
            if row_dir.is_dir():
                for rp in row_dir.glob("*.md"):
                    t, _, _ = body_of(rp)
                    pages[t.strip()] = rp
            esc = lambda s: s.replace("|", "\\|").replace("\n", " ").strip()
            out = [f"**{label}**", "", "| " + " | ".join(esc(h) for h in head) + " |",
                   "|" + "---|" * len(head)]
            for r in data:
                r = r + [""] * (len(head) - len(r))
                first = esc(r[0])
                rp = pages.get(r[0].strip())
                if rp in routes:
                    first = f"[{first}](/project/{routes[rp]}/)"
                out.append("| " + " | ".join([first] + [esc(c) for c in r[1:]]) + " |")
            return "\n".join(out) + "\n"

        body = CSV_LINK.sub(csv_table, body)

        def link(m):
            pid = re.search(r"([0-9a-f]{32})\.md$", unquote(m.group(2)))
            if pid and pid.group(1) in by_id:
                return f"[{m.group(1)}](/project/{by_id[pid.group(1)]}/)"
            return m.group(1)

        body = MD_LINK.sub(link, body)
        body = re.sub(r"\n{3,}", "\n\n", body)

        pub = C.parse_date(props.get("게시일", "")) or C.parse_date(
            props.get("생성 일시", props.get("생성일", ""))
        )
        tags = [t.strip() for t in props.get("태그", "").split(",") if t.strip()]
        fm = ["---", f"title: {json.dumps(title, ensure_ascii=False)}",
              f"description: {json.dumps(C.first_paragraph(body) or title, ensure_ascii=False)}"]
        if pub:
            fm.append(f"pubDate: '{pub}'")
        fm += [f"tags: {json.dumps(tags, ensure_ascii=False)}", "---", ""]
        (out_dir / "index.md").write_text("\n".join(fm) + body, encoding="utf-8")
        print(route)


if __name__ == "__main__":
    main()
