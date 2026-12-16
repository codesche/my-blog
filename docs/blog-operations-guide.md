# codesche.com 블로그 운영 가이드

> oopy → Astro 이전 작업 전체 요약 + 로컬 폴더에서 새 글을 쓰는 방법.
> Claude Code / Claude / Obsidian 어느 쪽으로 글을 쓰든 이 문서 하나만 보면 되도록 정리했습니다.
> 마지막 정리: 2026-12-16 (PR #14 머지 직후 기준)

---

## 0. 한눈에 보기

| 항목 | 내용 |
|---|---|
| 사이트 | https://codesche.com |
| 저장소 | github.com/codesche/my-blog (기본 브랜치 `main`) |
| 프레임워크 | Astro 7 + MDX, 정적 빌드 |
| 배포 | Cloudflare Workers Builds — `main`에 머지/푸시하면 자동 빌드·배포, PR마다 미리보기 URL |
| 새 글 위치 | `src/content/blog/<slug>.md` |
| 새 글 이미지 | `src/content/blog/assets/<slug>/` |
| 글 URL | `https://codesche.com/writing/<slug>/` |
| 새 글 만들기 | `npm run new -- "글 제목" "태그1,태그2"` |
| 미리보기 | `npm run dev` → http://localhost:4321 |
| 이전 원본 | Notion (oopy 원본 페이지). oopy 구독은 해지, Notion 원본은 보관 |

---

## 1. 지금까지 한 일 (oopy → Astro 이전)

### 1-1. 이전 흐름

1. **인벤토리** — Notion 원본의 카테고리별 인라인 DB 10개, 총 339편 확인.
2. **시범 이전 (PR #2)** — 5편 + `/about` 페이지 + 메인 About 카드.
3. **일반 글 일괄 이전 (PR #3)** — 하위 페이지 없는 글 299편. 이미지는 Notion 내보내기 zip에서 꺼내 글별 폴더에 저장.
4. **정리·SEO (PR #4)** — Assay·Dev-Assay 태그를 Essay로 통합, 2025-01-22로 잘못 들어간 날짜 22편을 Notion 생성일로 보정, `robots.txt`, `npm run new` 템플릿, `docs/writing-guide.md`, oopy 리다이렉트 매핑.
5. **하위 페이지 글 + Project (PR #5)** — Project 메뉴(프로젝트 10개 + 하위 페이지), 하위 페이지가 있는 글 35편 + 하위 페이지 525개를 `notes` 컬렉션으로 이전, 사이드바 독립 스크롤, **민감정보 전체 가림**(DB 비밀번호, 시크릿/API 키, 서버 IP, 개인 메일).
6. **디자인 (PR #6~#8)** — 흑백 매거진 테마 → **다크·골드 테마로 최종 확정**. 표 격자선, 여백 조정, 강의 노트 목차를 목록형으로.
7. **세부 다듬기 (PR #9~#13)** — About 경력 추가(네오소프트뱅크), 로고 옆 문구, 투명 배경 이미지에 흰 바탕, 빈 굵게 표시(`****`) 23곳 제거.
8. **oopy 의존 제거 (PR #14)** — 남은 `codesche.oopy.io` 링크를 내부 경로로 바꾸고 oopy 이미지 프록시 링크 제거. 저장소에 oopy 의존 없음 → oopy 해지.

### 1-2. PR 목록

| PR | 날짜 | 내용 |
|---|---|---|
| #1 | 2026-07-07 | Cloudflare Workers 자동 배포 설정 |
| #2 | 2026-12-15 | 시범 5편 + About 페이지 |
| #3 | 2026-12-15 | 일반 글 299편 |
| #4 | 2026-12-15 | 태그 통합, 날짜 보정, robots.txt, `npm run new`, 작성 가이드 |
| #5 | 2026-12-15 | Project 메뉴, 하위 페이지 글 35편 + 525개, 민감정보 가림 |
| #6 | 2026-12-15 | 흑백 테마, 표 격자선, 여백, 인프런 강의 목차 목록화 |
| #7 | 2026-12-15 | 비인프런 강의 5편 목차도 목록화 |
| #8 | 2026-12-16 | 다크·골드 테마, Noto Serif KR 제목, `^` 표 칸 병합, 쪼개진 인용 블록 합침 |
| #9 | 2026-12-16 | About에 네오소프트뱅크 경력, 자격증 연도 `[YYYY.MM]` 형식 |
| #10 | 2026-12-16 | 로고 옆 문구 `Build · Learn · Write` |
| #11 | 2026-12-16 | About 회사 링크 |
| #12 | 2026-12-16 | 투명 배경 이미지에 흰 바탕 |
| #13 | 2026-12-16 | 빈 굵게 표시 23곳 제거 |
| #14 | 2026-12-16 | 남은 oopy 링크 정리 |

### 1-3. 이전할 때 정한 변환 규칙

- slug = 한글 제목 그대로, 공백은 `-` (예: `API 개념` → `api-개념`)
- 태그 = Notion 태그 그대로 (사이드바 카테고리가 됨)
- 날짜 = Notion 게시일, 없으면 생성일
- description = 본문 첫 문단 120자
- Notion `aside`(콜아웃) → 인용문(`>`), Notion 자동 목차 제거
- 민감정보는 자리표시자로 가림 (`scripts/redact-secrets.py`)

### 1-4. 이전에 쓴 스크립트 (`scripts/`)

| 파일 | 용도 |
|---|---|
| `new-post.mjs` | 새 글 파일 + 이미지 폴더 생성 (`npm run new`) |
| `notion-to-astro.py` | Notion 내보내기 → 일반 글 변환 |
| `notion-nested-to-astro.py` | 하위 페이지가 있는 글 변환 (blog + notes) |
| `notion-project-to-astro.py` | Project 페이지 변환 (인라인 DB → 표) |
| `lecture-table-to-list.py` | 강의 목차 표 → 목록 |
| `redact-secrets.py` | 비밀번호·키·IP 가림 |

이전이 끝났으니 앞으로는 `new-post.mjs` 외에는 쓸 일이 거의 없습니다.

---

## 2. 사이트 구조

### 2-1. 메뉴와 URL

| 메뉴 | URL | 내용 |
|---|---|---|
| Home | `/` | 최근 글, About 카드 |
| Writing | `/writing/` | 전체 글 (최신순), 왼쪽 태그 사이드바 |
| 태그별 | `/writing/tags/<tag>/` | 태그는 소문자, 공백 → `-` |
| 글 | `/writing/<slug>/` | blog 컬렉션 |
| 하위 페이지 | `/writing/<부모 slug>/<하위>/` | notes 컬렉션 (이전한 글 전용) |
| Project | `/project/`, `/project/<이름>/...` | project 컬렉션 |
| About me | `/about` | `src/data/about.md` 내용 |
| RSS | `/rss.xml` | |
| Sitemap | `/sitemap-index.xml` | 빌드 때 자동 생성 |

### 2-2. 폴더 구조

```
my-blog/
├─ astro.config.mjs        # site 주소, 마크다운 플러그인(줄바꿈 유지, 표 감싸기·^ 병합), 코드 테마
├─ wrangler.jsonc          # Cloudflare Workers 설정 (dist/ 를 정적 자산으로 배포)
├─ public/                 # robots.txt, favicon, Pretendard 폰트
├─ scripts/                # new-post.mjs, 이전용 변환 스크립트
├─ docs/                   # 작업 기록, 작성 가이드, 이 문서
└─ src/
   ├─ content.config.ts    # 컬렉션 스키마 (blog / project / notes)
   ├─ content/
   │  ├─ blog/             # ★ 새 글은 여기
   │  │  └─ assets/<slug>/ # ★ 새 글 이미지는 여기
   │  ├─ notes/            # 이전한 글의 하위 페이지 (새로 쓸 일 거의 없음)
   │  └─ project/          # 프로젝트 페이지 (<이름>/index.md)
   ├─ data/about.md        # About 페이지 본문
   ├─ pages/               # index, about, writing/, project/, rss.xml.js
   ├─ layouts/             # BlogPost, WritingLayout, ProjectLayout
   ├─ components/          # Header, Footer, CategorySidebar, PostList ...
   └─ styles/global.css    # 테마 색·여백·표·인용문 스타일
```

### 2-3. 콘텐츠 스키마 (`src/content.config.ts`)

**blog** (새 글):

| 필드 | 필수 | 형식 / 설명 |
|---|---|---|
| `title` | ✅ | 글 제목 |
| `description` | ✅ | 목록·검색 결과·OG 설명. 한두 문장 |
| `pubDate` | ✅ | `'2026-12-16'` 또는 `'2026-12-16T21:00:00+09:00'` |
| `updatedDate` | | 수정일 |
| `heroImage` | | 대표 이미지. `./assets/<slug>/cover.png` (글 파일 기준 상대 경로) |
| `tags` | | 문자열 배열. 사이드바 카테고리가 됨 |

> ⚠️ **`draft` 필드는 없습니다.** `src/content/blog/`에 들어간 파일은 `main`에 올라가는 순간 공개됩니다.
> `draft: true`를 적어도 무시되고 그대로 발행되니, 초안은 저장소 밖(예: Obsidian의 다른 폴더)이나 별도 브랜치에 두세요.
> 루트 `CLAUDE.md`에 적힌 `series`, `level`, `draft` 필드도 아직 스키마에 없습니다. 필요해지면 스키마부터 추가해야 합니다.

**project / notes**: `title`, `description` 필수, `pubDate`, `tags` 선택. 폴더마다 `index.md` 하나.

### 2-4. 자주 쓰는 태그 (철자 그대로 쓸 것)

`SpringBoot` `BaekJoon` `Java` `Algorithm` `Programmers` `Database` `Computer Science` `ETC` `MySQL` `inflearn` `Essay` `Git` `Docker` `기술 정보` `Oracle` `TypeScript` `React` `Knowledge` `KOSTA` `JavaScript` `HTML` `fastcampus` `Thinking` `Redis` `PostgreSQL` `MSSQL` `Kotlin` `Infra` `CSS` `AWS` `AI` `JPA` `Test`

- 대소문자·띄어쓰기가 다르면 다른 카테고리로 갈라집니다 (`Springboot` ≠ `SpringBoot`).
- 새 태그는 자유롭게 만들어도 되지만, 1편짜리 태그가 늘어나면 사이드바가 길어집니다.

---

## 3. 디자인·작성 규칙

### 3-1. 테마 (확정)

- **다크·골드 단일 테마** — 배경 `#0c0b0a`, 크림색 본문, 골드 포인트, 제목 Noto Serif KR, 본문 Pretendard, 코드 D2Coding.
- 라이트/다크 토글 없음 (일부러 제거함, 다시 넣지 않기).
- "AI가 만든 느낌" 지양: 그라데이션, 파란 포인트, 그림자, hover 때 떠오르는 효과, 이모지 아이콘은 쓰지 않음.
- 로고 옆 문구: `Build · Learn · Write` (고정폭 대문자).
- 코드 블록 테마: shiki `vitesse-black`.

### 3-2. 본문 작성 규칙

| 항목 | 규칙 |
|---|---|
| 줄바꿈 | `remark-breaks` 사용 → **엔터 한 번이 실제 줄바꿈**. 문단을 나누려면 빈 줄 하나 |
| 여백 | 문단 간격 1.25em, 줄 간격 1.8로 맞춰져 있음. 빈 줄을 여러 개 넣어 간격을 벌리지 말 것 |
| 제목 | 본문은 `##`부터 시작 (`#`은 글 제목이 차지) |
| 표 | 일반 마크다운 표. 자동으로 격자선 + 가로 스크롤 박스로 감쌈 |
| 표 칸 병합 | 칸에 `^`만 쓰면 위 칸과 합쳐짐 (rowspan) |
| 인용문 | `>` 사용. 여러 문단을 한 인용으로 묶으려면 사이 빈 줄에도 `>`를 붙일 것 (안 그러면 쪼개진 인용 상자가 됨) |
| 코드 | ```` ```java ```` 처럼 언어 지정 |
| 링크 | 내 글은 `/writing/<slug>/` 내부 경로로. oopy 주소는 쓰지 않기 (해지됨) |
| 민감정보 | 비밀번호·API 키·서버 IP·개인 메일·전화번호는 본문에 쓰지 않기. 예시는 `<YOUR_API_KEY>` 처럼 |

인용문 예시:

```md
> 첫 번째 문단
>
> 두 번째 문단 — 같은 인용 상자 안에 들어감
```

### 3-3. 이미지

- 위치: `src/content/blog/assets/<slug>/`
- 본문: `![설명](./assets/<slug>/image-01.png)` — 빌드 때 webp로 자동 최적화
- **파일 이름에 공백·한글·괄호 피하기** (`image-01.png`, `login-flow.png` 같은 형식 권장). 공백이 꼭 있으면 `![](<./assets/폴더/파일 이름.png>)` 처럼 꺾쇠로 감쌀 것
- 투명 배경 PNG는 자동으로 흰 바탕이 깔려서 다크 테마에서도 보임
- `public/`에 넣은 이미지는 최적화되지 않으니 본문 이미지는 `assets/`에

---

## 4. 배포와 SEO

### 4-1. 배포

- **Cloudflare Workers Builds**가 GitHub 저장소와 연결되어 있음.
  - `main`에 푸시/머지 → `npm run build` → `dist/` 배포 → codesche.com 반영 (보통 1~3분)
  - PR(또는 다른 브랜치) 푸시 → 미리보기 URL 생성 (PR 댓글로 달림)
- 빌드가 실패하면 사이트는 직전 버전을 유지합니다. Cloudflare 대시보드 → Workers & Pages → `my-blog` → 배포 기록에서 로그 확인.
- 흔한 빌드 실패 원인: frontmatter 필수 필드 누락(`description` 빈 값은 통과하지만 없으면 실패), 날짜 형식 오류, 이미지 경로 오타.

### 4-2. SEO

- `astro.config.mjs`의 `site: 'https://codesche.com'` 기준으로 canonical, OG 태그, sitemap 생성.
- `public/robots.txt` → `Sitemap: https://codesche.com/sitemap-index.xml`
- **Google Search Console**: 도메인 속성 인증 완료(Cloudflare DNS TXT), sitemap 제출 완료(2026-12-15).
- 남은 선택 과제: 네이버 서치어드바이저 등록.
- `description`이 검색 결과 요약으로 쓰이니 매번 직접 쓰는 게 좋습니다.

---

## 5. 새 글 쓰는 방법

### 5-0. 처음 한 번 (로컬 준비)

```bash
git clone https://github.com/codesche/my-blog.git   # private 전환 후에도 본인 계정이면 그대로 됨
cd my-blog
npm install          # Node 22.12 이상 필요
```

### 5-1. 공통 흐름

```bash
git checkout main && git pull           # 1. 최신으로
npm run new -- "Spring Security 필터 체인 정리" "SpringBoot,Java"   # 2. 글 생성
# 3. src/content/blog/spring-security-필터-체인-정리.md 작성, 이미지는 assets/<slug>/에
npm run dev                              # 4. http://localhost:4321/writing/<slug>/ 확인
npm run build                            # 5. (선택) 빌드 오류 확인
git add src/content/blog
git commit -m "post: Spring Security 필터 체인 정리"
git push                                 # 6. main에 푸시 → 자동 배포
```

- 혼자 운영하니 **main에 바로 푸시**해도 됩니다. 먼저 모양을 보고 싶으면 브랜치를 만들어 푸시 → 미리보기 URL 확인 → main에 머지.
- 커밋 메시지 관례: `post: 제목`(새 글), `content: …`(기존 글 수정), `style: …`(디자인), `feat: …`(기능), `docs: …`(문서).
- `npm run new`를 안 쓰고 파일을 직접 만들어도 됩니다. 아래 템플릿을 복사하세요.

```md
---
title: "글 제목"
description: "목록과 검색 결과에 보일 한두 문장 요약"
pubDate: '2026-12-16T21:00:00+09:00'
tags: ["SpringBoot", "Java"]
---

## 들어가며

본문...

![설명](./assets/<slug>/image-01.png)
```

파일 이름(= slug = URL)은 소문자, 공백 → `-`. 한글 그대로 둬도 됩니다.

### 5-2. Claude Code로 쓸 때

저장소 폴더에서 Claude Code를 열면 루트 `CLAUDE.md`와 이 문서를 읽고 작업합니다. 요청 예시:

```
docs/blog-operations-guide.md 규칙대로 새 글 만들어줘.
제목: "Spring Security 필터 체인 정리", 태그: SpringBoot, Java
아래 메모를 튜토리얼 형식으로 정리하고, description도 써줘.
---
(메모 붙여넣기)
```

```
~/Downloads/diagram.png 를 이 글 이미지 폴더로 옮기고 본문 2번째 섹션에 넣어줘.
npm run build 로 오류 없는지 확인하고 "post: …" 로 커밋해줘.
```

- 다른 폴더(예: 개인 노트 폴더)에서 Claude Code를 쓰는 경우, 이 문서를 그 폴더에 복사해 두고 "이 가이드 형식으로 md 파일을 만들어줘"라고 한 뒤, 결과 파일을 `my-blog/src/content/blog/`로 옮기면 됩니다.
- 푸시까지 맡기면 바로 공개되니, 공개 전 확인하고 싶으면 "커밋만 하고 푸시는 하지 마" 또는 "브랜치로 PR 열어줘"라고 하세요.

### 5-3. Claude(웹/앱)로 쓸 때

저장소에 직접 접근하지 않는 경우:

1. 이 문서의 **5-1 템플릿과 3-2 작성 규칙**을 대화에 붙여넣고 "이 형식의 md 파일로 써줘"라고 요청.
2. 받은 내용을 `src/content/blog/<slug>.md`로 저장, 이미지는 `assets/<slug>/`에 직접 넣기.
3. `npm run dev`로 확인 후 커밋·푸시.

### 5-4. Obsidian으로 쓸 때

**추천 방식: 저장소의 `src/content/blog` 폴더를 Vault로 열기**

1. Obsidian → "Open folder as vault" → `my-blog/src/content/blog` 선택.
   (`.obsidian/` 설정 폴더는 이미 `.gitignore`에 들어 있어 커밋되지 않음)
2. 설정 → **Files and links**
   - `Use [[Wikilinks]]` → **끄기** (Astro는 `![[이미지]]` 문법을 못 읽음)
   - `New link format` → **Relative path to file**
   - `Default location for new attachments` → **In subfolder under current folder**, 폴더 이름 `assets`
     → 붙여넣은 이미지가 `assets/`에 저장되고 `![](assets/파일.png)` 형태로 들어감
3. 이미지를 붙여넣으면 `Pasted image 20261216….png` 처럼 **공백이 들어간 이름**이 생깁니다. 다음 중 하나:
   - 붙여넣은 뒤 파일 이름을 `image-01.png` 식으로 변경 (Obsidian이 링크도 같이 고쳐줌), 또는
   - 커뮤니티 플러그인 "Paste image rename" 등으로 붙여넣을 때 이름 지정
4. 새 글은 **Templates 코어 플러그인**에 5-1 템플릿을 등록해 두고 삽입. (`{{date:YYYY-MM-DD}}`로 날짜 자동 입력 가능)
5. 글 frontmatter는 Obsidian "Properties" 화면으로 보여도 그대로 YAML로 저장되니 문제없음. 단 `tags`는 **목록 형식**으로 유지.
6. 커밋·푸시는 터미널에서 5-1의 6단계, 또는 Obsidian Git 플러그인 사용.

**초안 관리**: `draft` 기능이 없으므로 쓰다 만 글은 저장소 밖 폴더(예: 별도 Vault의 `Drafts/`)에 두고, 완성되면 `src/content/blog/`로 옮기는 방식을 권장. Vault 안에 초안 폴더를 만들면 그 안의 `.md`도 발행되니 주의.

### 5-5. 기존 글 수정

- 파일을 고치고 `updatedDate: '2026-12-20'`를 추가하면 글에 수정일이 표시됩니다.
- **slug(파일 이름)는 바꾸지 않기** — URL이 바뀌어 검색 유입과 외부 링크가 끊깁니다.

---

## 6. 체크리스트

새 글 발행 전:

- [ ] `title`, `description`, `pubDate`, `tags` 채움
- [ ] 태그 철자가 기존과 같음 (2-4)
- [ ] 이미지가 `assets/<slug>/`에 있고 이름에 공백 없음
- [ ] 비밀번호·키·IP·개인 연락처 없음
- [ ] `npm run dev`에서 확인 (또는 `npm run build` 통과)

---

## 7. 참고 문서

- `docs/writing-guide.md` — 짧은 새 글 작성 가이드
- `docs/2026-12-15-monochrome-redesign.md` — 디자인 작업 기록 (이후 다크·골드로 교체)
- `docs/2026-10-05-site-redesign-and-category-navigation.md`, `docs/2026-07-07-about-portfolio-and-cloudflare-image-fix.md` — 초기 작업 기록
- Astro 문서: https://docs.astro.build
