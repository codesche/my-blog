#!/usr/bin/env node
// 새 글 만들기: npm run new -- "글 제목" [태그1,태그2]
// src/content/blog/<slug>.md 와 이미지 폴더 src/content/blog/assets/<slug>/ 를 만든다.
import { existsSync, mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const [title, tagArg = ''] = process.argv.slice(2);
if (!title) {
	console.error('사용법: npm run new -- "글 제목" [태그1,태그2]');
	process.exit(1);
}

const slug = title
	.normalize('NFC')
	.toLowerCase()
	.replace(/[\[\](){}<>:;,.!?'"`~@#$%^&*=+|\\/’“”—]/g, ' ')
	.trim()
	.replace(/\s+/g, '-')
	.replace(/-{2,}/g, '-');

const tags = tagArg
	.split(',')
	.map((t) => t.trim())
	.filter(Boolean);

const now = new Date();
const kst = new Date(now.getTime() + 9 * 60 * 60 * 1000).toISOString().slice(0, 19) + '+09:00';

const dir = 'src/content/blog';
const file = join(dir, `${slug}.md`);
if (existsSync(file)) {
	console.error(`이미 있는 글이에요: ${file}`);
	process.exit(1);
}
mkdirSync(join(dir, 'assets', slug), { recursive: true });

writeFileSync(
	file,
	`---
title: ${JSON.stringify(title)}
description: ""
pubDate: '${kst}'
tags: ${JSON.stringify(tags)}
---

<!-- 이미지는 ./assets/${slug}/ 폴더에 넣고 아래처럼 씁니다 -->
<!-- ![설명](./assets/${slug}/image-01.png) -->

`,
);
console.log(`만들었어요: ${file}`);
console.log(`이미지 폴더: ${join(dir, 'assets', slug)}/`);
