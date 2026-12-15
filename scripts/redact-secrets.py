#!/usr/bin/env python3
"""Mask credential values (passwords, secret keys, *_PASSWORD env vars) in Markdown content.

Usage: redact-secrets.py src/content"""
import re,sys
from pathlib import Path
KEY=r"(?:[\w.-]*password|passwd|pwd|[\w.-]*secret(?:[-_.]?key)?|client[-_]secret|secretKey|api[-_]?key)"
rules=[
 # yaml/properties: key: value / key=value at line start
 (re.compile(rf"^([ \t]*(?:-[ \t]*)?[\"']?(?!this\.){KEY}[\"']?[ \t]*[:=][ \t]*)([\"']?)(?![\"']?(?:\$\{{|<|\(|$|[A-Za-z_]\w*[;)]))([^\s\"',#;]+)\2[ \t]*(?=$|#|//|,)", re.I|re.M), lambda m: f"{m.group(1)}{m.group(2)}<REDACTED>{m.group(2)}"),
 # env vars in docker run / compose
 (re.compile(r"((?:[A-Z_]*PASSWORD)[ \t]*[=:][ \t]*)([\"']?)(?![\"']?(?:\$|\{|<|루트|비밀))([^\s\"']+)\2"), lambda m: f"{m.group(1)}{m.group(2)}<REDACTED>{m.group(2)}"),
 # Java/JS string literal assigned to password/secret variable
 (re.compile(r"((?:String|final|const|let|var|static)[^=\n]*?\b\w*(?:[Pp]assword|PASSWORD|[Ss]ecret|SECRET)\w*\s*=\s*\")([^\"\n]+)(\")"), lambda m: f"{m.group(1)}<REDACTED>{m.group(3)}"),
]
skip={"보안-취약점-실전-대응-java·js-코드로-보는-공격-유형별-취약점과-수정법.md","javascript-실무-활용-패턴-성능-보안.md","javascript-기본-문법-완전-정복.md","typescript-기본-문법-완전-정복-타입-시스템부터-실무-패턴까지.md","k6-부하-테스트-진행-dungeontalk.md"}
tot=0
for p in Path(sys.argv[1]).rglob("*.md"):
    if p.name in skip: continue
    s=o=p.read_text(encoding="utf-8")
    for r,f in rules: s=r.sub(f,s)
    if s!=o:
        n=sum(1 for a,b in zip(o.split("\n"),s.split("\n")) if a!=b); tot+=n
        p.write_text(s,encoding="utf-8"); print(n,p)
print("lines",tot)
