"""인프런 강의 글의 Notion DB 표(이름 | 태그)를 Essay 목록과 같은 형태의 HTML 목록으로 바꾼다.

- 태그 열은 버린다.
- 각 행: 하위 페이지의 날짜 + 제목 + 설명(제목과 같으면 생략).
- 링크가 없는 행(하위 페이지가 없는 항목)은 링크 없이 제목만 둔다.
- 표 위의 굵은 DB 이름은 "전체 N개의 강의 노트"로 바꾸고, 행이 없는 빈 표는 지운다.

usage: python3 scripts/lecture-table-to-list.py <blog md> [...]
"""
import html, re, sys, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
NOTES = ROOT / 'src/content/notes'


def front(path):
    t = path.read_text(encoding='utf-8')
    m = re.match(r'---\n(.*?)\n---', t, re.S)
    data = {}
    for line in (m.group(1) if m else '').splitlines():
        k, _, v = line.partition(':')
        v = v.strip()
        if v[:1] in '"\'' and v[-1:] == v[:1]:
            v = v[1:-1].replace('\\"', '"')
        data[k.strip()] = v
    return data


def fmt_date(s):
    try:
        d = datetime.date.fromisoformat(s[:10])
    except ValueError:
        return ''
    return d.strftime('%b ') + str(d.day) + d.strftime(', %Y')


def cell_to_item(cell):
    cell = cell.strip()
    m = re.match(r'^\[(.*)\]\((/writing/[^)]+)\)$', cell)
    if not m:
        title = re.sub(r'\\(.)', r'\1', cell)
        return f'<li><span class="lecture-item"><span class="l-date"></span><span class="l-body"><span class="l-title">{html.escape(title)}</span></span></span></li>'
    title, href = m.group(1), m.group(2)
    title = re.sub(r'\\(.)', r'\1', title)
    note = NOTES / href.strip('/').split('/', 1)[1] / 'index.md'
    data = front(note) if note.exists() else {}
    date = fmt_date(data.get('pubDate', ''))
    desc = data.get('description', '').strip()
    if desc == title or desc == data.get('title'):
        desc = ''
    desc_html = f'<span class="l-desc">{html.escape(desc)}</span>' if desc else ''
    return (
        f'<li><a class="lecture-item" href="{html.escape(href)}">'
        f'<span class="l-date">{date}</span>'
        f'<span class="l-body"><span class="l-title">{html.escape(title)}</span>{desc_html}</span>'
        f'</a></li>'
    )


def convert(path):
    lines = path.read_text(encoding='utf-8').split('\n')
    out, i, changed = [], 0, False
    while i < len(lines):
        if re.match(r'^\| *이름 *\|', lines[i]) and i + 1 < len(lines) and re.match(r'^\|[-| ]+\|$', lines[i + 1]):
            i += 2
            items = []
            while i < len(lines) and lines[i].startswith('|'):
                first = lines[i].strip().strip('|').split(' | ')[0] if ' | ' in lines[i] else lines[i].strip()[1:-1]
                items.append(cell_to_item(first))
                i += 1
            # 표 바로 위의 굵은 DB 이름(**...**)은 "전체 N개의 강의 노트"로 바꾼다
            while out and out[-1] == '':
                out.pop()
            if out and re.match(r'^\*\*.*\*\*$', out[-1]):
                out.pop()
                while out and out[-1] == '':
                    out.pop()
            if out:
                out.append('')
            if items:
                out.append(f'<p class="lecture-count">전체 {len(items)}개의 강의 노트</p>')
                out.append('')
                out.append('<ul class="lecture-list">\n' + '\n'.join(items) + '\n</ul>')
            changed = True
            continue
        out.append(lines[i])
        i += 1
    if changed:
        path.write_text('\n'.join(out), encoding='utf-8')
    return changed


if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(('converted ' if convert(pathlib.Path(p)) else 'skipped   ') + p)
