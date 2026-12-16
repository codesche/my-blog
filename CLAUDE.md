# CLAUDE.md — codesche Astro Blog

Claude Code가 이 저장소에서 작업할 때 참고할 컨텍스트입니다. 세션 시작 시 이 파일을 먼저 읽고 진행하세요.

## 1. 프로젝트 개요

- **운영자**: 하민성 (GitHub: codesche) — Junior Backend Developer, 4년차
- **목적**: 기존 Oopy 블로그(codesche.oopy.io)를 Astro로 이전, SEO·커스텀 도메인·수익화 기반 마련
- **핵심 정체성**: 의료 인터페이스(.NET/C#, HL7, ASTM) 경험을 Java/Spring Boot로 확장한 백엔드 개발자.
  현재는 AppSec/Secure Backend/DevSecOps 방향으로 커리어를 전환 중이며, 이 블로그가 그 학습·포트폴리오 기록 공간임.
- **콘텐츠 전략**: "1 세션 → 4 asset" 원칙 (GitHub repo, 블로그 포스트, 다이어그램/벤치마크, 숏폼 요약).
  글을 쓸 때 이 4개 자산 중 어떤 걸 만드는 작업인지 항상 인지할 것.
- **1일 1커밋** 습관 유지 중 — 작은 단위 커밋을 선호함. 큰 변경은 여러 커밋으로 쪼갤 것.

## 2. 진로 방향 5가지 — 블로그가 담당하는 역할

이 블로그는 단순 기록용이 아니라 아래 5가지 목표를 지원하는 플랫폼임. 콘텐츠나 페이지를 만들 때 이 중 어떤 목표에 기여하는지 항상 염두에 둘 것.

**현재 우선순위: 1~4번 진행 중. 5번(영어 학습 루트)은 보류 — i18n 라우팅, 영문 포스트 관련 작업은 별도 요청 전까지 진행하지 않음.**

1. **개발자 역량 강화 & 실시간 기록** *(진행 중)* — GitHub 커밋과 블로그 포스트를 동기화. AppSec 로드맵(LV.00~LV.09) 진행을 실시간으로 반영.
2. **프리랜서 마케팅** *(진행 중)* — `/portfolio` 페이지가 실질적인 영업 자료 역할. AS-IS/TO-BE/수치 패턴으로 신뢰도 확보.
3. **강사 역량 입증** *(진행 중)* — 학습 내용을 "가르칠 수 있는 수준"으로 정제한 튜토리얼형 포스트 필요 (단순 회고가 아니라 남이 따라할 수 있는 설명 구조).
4. **외주 신뢰 확보용 플랫폼** *(진행 중)* — 사이트 자체의 완성도(속도, SEO, 안정성)가 곧 "이 사람에게 맡겨도 되는가"의 증거. 성능/보안 관련 배지나 지표(Lighthouse 점수 등)를 눈에 띄게 노출하는 것도 고려.
5. **영어 학습 루트 개척** *(보류)* — 주요 포스트를 영문으로도 작성/병행 발행하는 i18n 구조. 1~4번이 안정화된 후 착수.

## 3. 기술 스택

- Astro 7.x + MDX, Content Collections (`src/content.config.ts`)
- 배포: Cloudflare Workers Builds — `main` 머지 시 자동 배포, PR마다 미리보기 URL (`wrangler.jsonc`)
- 스타일: `src/styles/global.css` (Tailwind 미사용). 다크·골드 단일 테마, 토글 없음
- 배지/스킬 표시 등 시각 요소는 SVG 또는 간단한 컴포넌트로, 무거운 JS 라이브러리 지양 (Astro의 zero-JS 철학 유지)

> 운영 전반(이전 이력, 작성 규칙, 이미지, 배포, Obsidian/Claude로 글 쓰는 법)은 `docs/blog-operations-guide.md` 참고.

## 4. Content Collection 스키마

실제 스키마는 `src/content.config.ts`. 새 글은 `blog` 컬렉션:

| 필드 | 필수 | 설명 |
|---|---|---|
| `title` | ✅ | 제목 |
| `description` | ✅ | 목록·검색 결과 요약 |
| `pubDate` | ✅ | `'2026-12-16'` 또는 `'2026-12-16T21:00:00+09:00'` |
| `updatedDate` | | 수정일 |
| `heroImage` | | `./assets/<slug>/cover.png` |
| `tags` | | 사이드바 카테고리. 기존 태그 철자 그대로 |

- `project`, `notes` 컬렉션은 oopy에서 옮긴 프로젝트·하위 페이지용 (`<폴더>/index.md`).
- `series`, `level`(AppSec 로드맵), `draft` 필드는 **아직 없음**. 필요해지면 스키마에 먼저 추가할 것. 지금은 `draft: true`를 써도 무시되고 발행됨.

## 5. 사이트 구조

```
src/
  content/blog/<slug>.md       ← 새 글 (URL: /writing/<slug>/)
  content/blog/assets/<slug>/  ← 새 글 이미지
  content/notes/               ← 이전한 글의 하위 페이지 (/writing/<부모>/<하위>/)
  content/project/             ← 프로젝트 (/project/...)
  data/about.md                ← About 본문
  pages/
    index.astro
    about.astro
    writing/index.astro, writing/[...slug].astro, writing/tags/[tag].astro
    project/index.astro, project/[...slug].astro
    rss.xml.js
  layouts/
  components/
```

- `/portfolio` 페이지는 아직 없음 (섹션 6은 만들 때의 지침).
- 새 글 생성: `npm run new -- "제목" "태그1,태그2"`

## 6. About / Portfolio 페이지 — 작성 지침

이력서·포트폴리오 PDF를 기반으로 요약 페이지를 만들 때는 아래 원칙을 따를 것.

### About 페이지 (`/about`)
- 자기소개는 이력서 문구를 그대로 복붙하지 말고, 블로그 톤에 맞게 다시 쓸 것 (간결하고 직접적인 문체 유지)
- 포함할 것: 경력 요약(3년 11개월, 의료 인터페이스 → Spring 확장), 핵심 가치관(1일 1커밋, Clean Code/Test 습관), 현재 방향성(AppSec/Secure Backend)
- 경력 타임라인은 표 또는 세로 타임라인 컴포넌트로 시각화 (휴니버스글로벌 → 디무브 → ACK)
- 연락처(GitHub, 블로그)는 노출, **전화번호/개인 이메일 등 민감 정보는 블로그에 올리지 않음** — 별도 채널(GitHub profile, 이력서 PDF 링크)로 안내

### Portfolio 페이지 (`/portfolio`)
- 프로젝트별 카드 또는 섹션: DungeonTalk, MoodBook, DoDream, Lazier
- 각 프로젝트는 **AS-IS → TO-BE → 결과(수치)** 구조로 요약 (예: 로그인 p95 26.9s → 개선, N+1 해결, 처리량 12% 증가 등)
- 기술 스택은 뱃지 형태로 표시
- 상세 회고나 아키텍처 다이어그램은 블로그 포스트로 별도 작성 후 "자세히 보기" 링크 연결 — 포트폴리오 페이지 자체는 스캔하기 쉽게 요약만
- 수상 이력(DungeonTalk 최우수상, DoDream 최우수 프로젝트 등)은 짧게 배지/리스트로 노출

### 톤 & 원칙
- 과장된 마케팅 문구 지양, 수치와 사실 기반 서술 (이력서의 "AS-IS/TO-BE/수치" 패턴을 블로그 어투에도 유지)
- 이력서에 없는 내용을 창작하지 말 것 — 업로드된 이력서/포트폴리오 PDF 내용에만 기반해서 작성
- 개인정보(전화번호, 생년월일, 개인 이메일)는 어떤 페이지에도 노출하지 않음

## 7. Claude Code가 적극적으로 할 수 있는 작업

- `about.astro`, `portfolio.astro` 초안 작성 및 반복 개선
- 이력서/포트폴리오 PDF 내용을 frontmatter가 있는 마크다운 포스트로 변환 (예: "DungeonTalk 회고" 포스트)
- 프로젝트 아키텍처 다이어그램을 Mermaid 또는 SVG로 재현
- Skill 뱃지 컴포넌트, 타임라인 컴포넌트 등 재사용 가능한 Astro 컴포넌트 제작
- RSS/sitemap/OG 메타태그 세팅 및 검증
- 커밋 단위 분리 제안 (1일 1커밋 습관에 맞게)
- Cloudflare Pages 배포 설정 점검 (`astro.config.mjs`의 `site`, `output` 필드 등)

## 8. 하지 말아야 할 것

- 이력서의 개인정보(전화번호, 생년월일, 개인 이메일)를 사이트나 커밋 메시지에 노출
- AppSec 로드맵 레벨을 실제 진행 상황보다 앞서 "완료"로 표기
- 검증 안 된 성능 수치를 임의로 각색 — 포트폴리오 원문 수치만 사용
