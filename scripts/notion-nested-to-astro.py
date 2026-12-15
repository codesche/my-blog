#!/usr/bin/env python3
"""Convert Notion posts that have sub-pages ("parent + sub-pages" layout).

The top page becomes a normal Writing post: src/content/blog/<slug>.md
(images in src/content/blog/assets/<slug>/). Every sub-page with content goes
to the `notes` collection: src/content/notes/<slug>/<sub>/.../index.md
(images next to it) and is served at /writing/<slug>/<sub>/.

Usage: notion-nested-to-astro.py <repo root> <linkmap.json> <top page .md> [...]
  linkmap.json maps Notion id -> slug of existing Writing posts; it is
  updated with the new parent slugs.
"""
import csv
import json
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import unquote

import importlib.util as _u


def _load(name, file):
    spec = _u.spec_from_file_location(name, Path(__file__).with_name(file))
    mod = _u.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


C = _load("C", "notion-to-astro.py")
_P = _load("P", "notion-project-to-astro.py")
CSV_LINK, ID_RE, body_of, glob_escape, has_content, strip_id = (
    _P.CSV_LINK, _P.ID_RE, _P.body_of, _P.glob_escape, _P.has_content, _P.strip_id)


LOOSE_IMG = re.compile(
    r"!\[((?:[^\[\]\n]|\[[^\]\n]*\])*)\]\(([^\s)]+?\.(?:png|jpe?g|gif|webp|svg|bmp))\)", re.I
)


# credentials that appear in study notes: never publish them
REDACT = [
    (re.compile(r"sk-(?:proj-)?[A-Za-z0-9_-]{20,}"), "<OPENAI_API_KEY>"),
    (re.compile(r"[0-9]+-[a-z0-9]+\.apps\.googleusercontent\.com"), "<GOOGLE_CLIENT_ID>"),
    (re.compile(r"GOCSPX-[A-Za-z0-9_-]+"), "<GOOGLE_CLIENT_SECRET>"),
    (re.compile(r"((?:apiKey|appkey|serviceKey)=)[A-Za-z0-9%]{20,}", re.I), r"\1<API_KEY>"),
]


def redact(text: str) -> str:
    for pat, rep in REDACT:
        text = pat.sub(rep, text)
    return text


def collect(top: Path):
    title, _, _ = body_of(top)
    top_slug = C.make_slug(title)
    routes = {top: top_slug}
    sub_dir = top.with_name(strip_id(top.stem))
    if sub_dir.is_dir():
        for p in sorted(sub_dir.rglob("*.md")):
            if not has_content(p):
                continue
            rel = p.relative_to(sub_dir)
            parts, cur = [], sub_dir
            for x in rel.parent.parts:
                if list(cur.glob(f"{glob_escape(x)} *.md")):
                    parts.append(C.make_slug(strip_id(x)))
                cur = cur / x
            t, _, _ = body_of(p)
            parts.append(C.make_slug(t) or "page")
            r = "/".join([top_slug] + parts)
            while r in routes.values():  # same title twice under one parent
                r += "-2"
            routes[p] = r
    return routes


def convert_page(src, route, is_top, repo, routes, url_of):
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
    if is_top:
        md_path = repo / "src/content/blog" / f"{route}.md"
        img_dir = repo / "src/content/blog/assets" / route
        img_ref = f"./assets/{route}/"
    else:
        md_path = repo / "src/content/notes" / route / "index.md"
        img_dir = md_path.parent
        img_ref = "./"
    md_path.parent.mkdir(parents=True, exist_ok=True)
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
        img_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p, img_dir / name)
        alt = "" if re.match(r"image( \d+)?\.\w+$", alt) or "[" in alt else alt
        return f"![{alt}]({img_ref}{name})"

    body = C.IMG.sub(img, body)
    # leftovers: alt text holding a link, or a path cut off mid-parenthesis
    body = LOOSE_IMG.sub(lambda m: img(m) if not m.group(2).startswith("./") else m.group(0), body)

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
                first = f"[{first}](/writing/{routes[rp]}/)"
            out.append("| " + " | ".join([first] + [esc(c) for c in r[1:]]) + " |")
        return "\n".join(out) + "\n"

    body = CSV_LINK.sub(csv_table, body)

    def link(m):
        pid = re.search(r"([0-9a-f]{32})\.md$", unquote(m.group(2)))
        if pid and pid.group(1) in url_of:
            return f"[{m.group(1)}](/writing/{url_of[pid.group(1)]}/)"
        return m.group(1)

    body = C.MD_LINK.sub(link, body)
    body = re.sub(r"\n{3,}", "\n\n", body)
    body = redact(body)

    pub = (C.parse_date(props.get("게시일", ""))
           or C.parse_date(props.get("생성 일시", props.get("생성일", "")))
           or C.parse_date(props.get("최종 편집 일시", "")))
    tags = [t.strip() for t in props.get("태그", "").split(",") if t.strip()]
    tags = ["Essay" if t in ("Assay", "Dev-Assay") else t for t in tags]
    fm = ["---", f"title: {json.dumps(title, ensure_ascii=False)}",
          f"description: {json.dumps(C.first_paragraph(body) or title, ensure_ascii=False)}"]
    if pub:
        fm.append(f"pubDate: '{pub}'")
    elif is_top:
        raise SystemExit(f"no date for {src}")
    fm += [f"tags: {json.dumps(tags, ensure_ascii=False)}", "---", ""]
    md_path.write_text("\n".join(fm) + body, encoding="utf-8")


def main():
    repo, lm_path, tops = Path(sys.argv[1]), Path(sys.argv[2]), [Path(a) for a in sys.argv[3:]]
    linkmap = json.loads(lm_path.read_text())
    all_routes = {}
    per_top = []
    for top in tops:
        r = collect(top)
        per_top.append(r)
        all_routes.update(r)
    url_of = dict(linkmap)
    for p, r in all_routes.items():
        m = ID_RE.search(p.name)
        if m:
            url_of[m.group(1)] = r
    for routes in per_top:
        for src, route in routes.items():
            convert_page(src, route, "/" not in route, repo, routes, url_of)
        top = next(iter(routes))
        print(f"{next(iter(routes.values()))}\t{len(routes) - 1}")
        linkmap[ID_RE.search(top.name).group(1)] = routes[top]
    lm_path.write_text(json.dumps(linkmap, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
