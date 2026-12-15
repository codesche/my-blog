# 새 글 작성 가이드

## 1. 글 만들기

```bash
npm run new -- "글 제목" "태그1,태그2"
```

- `src/content/blog/<slug>.md` 파일이 만들어집니다. slug는 제목에서 자동으로 생성됩니다(한글 유지, 공백 → `-`).
- 이미지 폴더 `src/content/blog/assets/<slug>/`도 함께 만들어집니다.

## 2. frontmatter

| 필드 | 필수 | 설명 |
|---|---|---|
| `title` | ✅ | 글 제목 |
| `description` | ✅ | 목록·검색 결과에 보이는 한두 문장 요약 |
| `pubDate` | ✅ | 발행일 (`2026-12-15` 또는 `2026-12-15T20:00:00+09:00`) |
| `updatedDate` | | 수정일 |
| `heroImage` | | 대표 이미지 (`./assets/<slug>/cover.png`) |
| `tags` | | 태그 = 사이드바 카테고리. 기존 태그 철자를 그대로 쓸 것 (예: `SpringBoot`, `MySQL`, `BaekJoon`) |

## 3. 이미지

이미지 파일을 `assets/<slug>/`에 넣고 상대 경로로 씁니다. 빌드할 때 webp로 자동 최적화됩니다.

```md
![설명](./assets/<slug>/image-01.png)
```

## 4. 확인과 배포

```bash
npm run dev     # http://localhost:4321 에서 미리보기
npm run build   # 빌드 오류 확인
```

main에 머지하면 Cloudflare가 자동으로 배포합니다. PR을 열면 미리보기 URL이 댓글로 달립니다.
