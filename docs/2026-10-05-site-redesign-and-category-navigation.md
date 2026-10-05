# 사이트 구조 개편, 다크모드, 댓글 실험, 카테고리 내비게이션

작성일: 2026-10-05 (실제 작업 기간: 2026-08-16 ~ 2026-08-17, 세션 다수에 걸쳐 진행)

다음 세션에서 이어서 작업하기 위해 지금까지 진행한 내용을 정리한다. 커밋 여부를 섹션마다 명시했으니, 다음 세션 시작 시 "7. 커밋 현황"부터 확인할 것.

## 1. 라우트 구조 전면 개편

메뉴 이름을 Home / Writing / Project / Resume(이후 삭제)로 바꾸면서 실제 URL 경로도 함께 변경했다.

- `/blog` → `/writing` (`src/pages/writing/index.astro`, `src/pages/writing/[...slug].astro`)
- `/portfolio` → `/project` (`src/pages/project.astro`)
- `/about` → `/resume` → **이후 요청으로 완전 삭제** (헤더 링크, 페이지 파일 모두 제거)
- 4개 페이지(Home/Writing/Project/Resume) 콘텐츠는 한 차례 완전 초기화 후 재작성함 (About/Portfolio에 있던 이력서·포트폴리오 상세 콘텐츠는 모두 제거됨 — 필요하면 `235eaff`, `d496e39` 이전 커밋에서 복원 가능)
- `rss.xml.js`의 post link도 `/writing/{id}/`로 갱신

커밋: `799009e`, `3461d20`, `c1402a1`, `f78ffc1`, `2b3f5f9`, `d496e39` 등 (2026-08-16 저녁대)

## 2. Home / Writing 페이지 콘텐츠 및 디자인

- Home에 자기소개 문구 반영 (사용자가 직접 준 텍스트 그대로 사용 — "안녕하세요, codesche입니다..." 문단)
- Home에 "Latest Writing" 섹션 추가: 최신순 정렬 후 **상위 25개**까지 카드 형태로 노출 (`posts.slice(0, 25)`), "All posts →" 링크로 `/writing` 연결
- Writing 목록 페이지는 카드형 레이아웃으로 재구성: 날짜, 제목, 설명, 태그 배지를 한 줄씩 보여주는 `PostList` 형태 (이후 3번 참고— 지금은 컴포넌트로 분리됨)
- 참고 디자인: 사용자가 첨부한 스크린샷(다른 개발자 블로그의 홈 화면)의 레이아웃 패턴만 차용 — 저작권/개인정보 문제로 **해당 블로그의 실제 이름·자기소개 문구는 복사하지 않았음**, 구조(eyebrow 배지 + 큰 타이틀 + "Latest Writing" + 카드 리스트)만 참고

커밋: `2b3f5f9 feat: 블로그 전면 수정`

## 3. 콘텐츠 스키마 변경

`src/content.config.ts`에 `tags` 필드 추가:

```ts
tags: z.array(z.string()).default([]),
```

- 실제 포스트(`using-ai-effectively.md`)에 `tags: ['AI', 'Productivity', 'Backend']` 적용
- `pubDate` 형식을 날짜 전용 문자열(`'Aug 16 2026'`)에서 **시간 + KST 오프셋 포함 ISO 문자열**(`'2026-08-16T23:40:00+09:00'`)로 변경 — Writing 페이지에서 "날짜 + 시간"을 보여주기 위함
- 더미 Lorem Ipsum 포스트(first-post, second-post, third-post, markdown-style-guide, using-mdx)는 이후 두 차례 커밋(`8132bd1`, `a813a62`)으로 **전부 삭제**. 현재 `src/content/blog/`에는 `using-ai-effectively.md` 한 개만 존재.
- ⚠️ `CLAUDE.md`에 적혀 있는 목표 스키마(`series`, `level`, `draft` 필드 포함)는 **아직 구현되지 않음**. 현재 실제 스키마는 `title`, `description`, `pubDate`, `updatedDate?`, `heroImage?`, `tags` 뿐임 — 로드맵(LV.00~LV.09) 관련 작업을 시작하면 이 차이를 먼저 메워야 함.

## 4. 다크/라이트 모드

- `src/components/ThemeToggle.astro`: 헤더에 토글 버튼 추가, 클릭 시 `<html data-theme>` 속성 변경 + `localStorage` 저장
- `BaseHead.astro`에 FOUC 방지용 동기 스크립트 삽입 (localStorage → 없으면 `prefers-color-scheme` 순으로 판단해 첫 페인트 전에 `data-theme` 설정)
- `global.css`에 `:root[data-theme='dark']` 블록으로 `--accent`, `--black`, `--gray`, `--gray-light`, `--gray-dark`, `--bg` 전부 다크 변형 정의
- 모든 페이지 스타일이 이 CSS 변수를 참조하도록 되어 있어서 라이트/다크 전환 시 추가 작업 없이 자동 적용됨

커밋: `0e36c0c` 포함 (반응형 수정과 함께 커밋됨)

## 5. 소셜 링크 정리

- **헤더**: 기존 Astro 템플릿 기본 아이콘(Mastodon/Twitter/GitHub) 전부 제거, 그 자리에 다크모드 토글만 남김
- **푸터**: GitHub / Gmail / Brunch / LinkedIn 4개 아이콘으로 교체, 실제 링크 연결
  - GitHub → `https://github.com/codesche`
  - Gmail → `mailto:codesche@gmail.com`
  - Brunch → `https://brunch.co.kr/@codesche`
  - LinkedIn → `https://www.linkedin.com/in/codesche/`
  - ⚠️ Brunch 아이콘은 실제 브런치 로고를 정확히 재현할 수 없어서 범용 "편집/글쓰기" 아이콘(연필 모양)으로 대체함 — 공식 로고 에셋을 받으면 교체 필요

커밋: `d496e39 feat: Header, Footer 수정`

## 6. 폰트 작업 (두 단계로 진행됨)

**1단계 (`3dd07b3`)**: 사용자가 보유한 D2Coding 리거처 폰트(`D2Coding-Ver1.3.2-20180524-ligature`)를 TTF→WOFF2로 변환해 전체 사이트 폰트로 적용, 폰트 크기도 전반적으로 축소 (body 20px→16px, h1 3.05em→2.1em 등)

**2단계 (이후 피드백 반영, 아직 커밋 메시지상 명확히 분리되지 않음 — `0e36c0c` 전후로 추정)**: D2Coding이 본문 가독성에 좋지 않다는 피드백을 받아,
- 본문(`body`)은 시스템 산세리프 스택으로 전환: `-apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', 'Noto Sans KR', ...` (다운로드 비용 없음, 한글 렌더링 검증된 표준 스택)
- D2Coding은 `<code>`/`<pre>` 코드 블록과 헤더 로고 마크(`</>`)에만 남김 — 원래 의도(코딩 폰트)에 맞는 용도로 재배치
- 폰트 **크기**는 요청대로 그대로 유지
- `astro.config.mjs`의 `<Font>` 컴포넌트에서 `preload` 제거 (더 이상 본문 렌더링 critical path가 아니므로)
- 이제 쓰지 않는 Atkinson 폰트 파일(`atkinson-regular.woff`, `atkinson-bold.woff`) 삭제

## 7. 반응형 레이아웃 수정

- **버그**: 모바일(≤375px)에서 헤더 `nav`에 `flex-wrap`이 없어서 로고 텍스트와 네비 링크가 중간에 깨져서 줄바꿈되는 문제 발견 → 수정
- 수정 내용 (`Header.astro`): `nav { flex-wrap: wrap; }` + 600px 이하에서 로고/토글은 한 줄, 네비 링크(Home/Writing/Project)는 그 아래 줄에 가운데 정렬로 배치
- **헤더 로고 간소화**: "codesche Dev Blog" 텍스트 → `</>` 아이콘 마크(D2Coding 폰트 사용) + "codesche" 짧은 텍스트로 교체. `SITE_TITLE`(consts.ts)은 `<title>`/OG 메타/RSS용으로 그대로 유지, 헤더 컴포넌트만 별도로 간소화된 텍스트 사용

커밋: `0e36c0c fix: 레이아웃 수정 (반응형)`

## 8. 포스트 상세 페이지 — 메타 정보 (날짜/시간 + 읽기 시간)

- `src/utils/readingTime.ts`: 마크다운에서 코드블록/링크/마크다운 기호를 제거한 뒤 문자 수 기준(초당 500자)으로 분 단위 읽기 시간 추정
- `src/pages/writing/[...slug].astro`에서 `post.body`(원본 마크다운)를 기반으로 읽기 시간 계산 후 `BlogPost` 레이아웃에 `readingTime` prop으로 전달
- `BlogPost.astro`에 달력 아이콘 + 날짜/시간(KST, `FormattedDate` 컴포넌트의 `showTime` prop 활용) / 책 아이콘 + "N MIN READ" 메타 행 추가 — 제목 위에 가운데 정렬로 표시
- `FormattedDate.astro`에 `showTime?: boolean` prop 추가 (`Asia/Seoul` 타임존, `timeZoneName: 'short'`)

커밋: `4b2077d feat: 게시글 Read Time 추가`

## 9. 댓글 기능 (giscus) — 추가했다가 제거함

- GitHub Discussions 기반 댓글 위젯(giscus)을 구현 (`src/components/Comments.astro`, `consts.ts`에 `GISCUS_REPO`/`GISCUS_REPO_ID`/`GISCUS_CATEGORY`/`GISCUS_CATEGORY_ID` 추가)
- giscus는 **저장소가 public이어야** 동작하는데, `codesche/my-blog`가 현재 private임을 확인 (`curl` 응답 404)
- 사용자가 "repo를 private으로 유지해야 해서 보류"라고 결정 → **이후 댓글 기능 자체를 완전히 제거**하기로 함 (`Comments.astro` 삭제, `BlogPost.astro`/`consts.ts`에서 관련 코드 전부 제거)
- 참고: 나중에 댓글을 다시 붙이고 싶다면, 블로그 소스 저장소는 private으로 유지하면서 **댓글 전용 public 저장소를 별도로 만들어 연결**하는 방법이 있음 (코드는 비공개, 댓글만 공개 가능)

커밋: `51fe763 feat: 댓글 기능 추가` → `79ae1bb fix: 댓글 기능 제거`

## 10. Notion / Obsidian 글쓰기 연동 — 논의만 하고 보류 상태

- **Notion**: 포스트를 Notion에서 먼저 쓰고 마크다운으로 변환해 블로그에 반영하는 워크플로우 가능 여부를 물어봄 → 가능하다고 답변. 최근 열어본 Notion 페이지 목록을 확인했으나 블로그 초안으로 보이는 페이지가 없어서, 사용자가 전용 페이지/DB 링크를 주면 그때 변환 작업 진행하기로 하고 **"일단 대기"** 상태로 보류됨.
- **Obsidian**: Notion 대신 Obsidian을 쓰기로 방향 전환. 추천한 구조:
  - Obsidian 볼트 루트를 `src/content/blog/` 폴더 자체로 지정 (변환 단계 없이 바로 Astro 포스트가 됨)
  - Obsidian 설정에서 "위키링크 사용" 끄기, "새 링크 형식"을 상대 경로로 설정 (Astro/MDX가 `[[위키링크]]` 문법을 이해하지 못하므로)
  - `.gitignore`에 `.obsidian/` 추가 필요 — **사용자가 이미 직접 추가한 상태** (git status상 `.gitignore`가 수정되어 있음, 내가 한 작업 아님)
  - **미해결 질문**: 초안(draft) 글을 어떻게 다룰지 — (a) `src/content/blog/` 바깥의 별도 폴더에서 작업 후 완성본만 옮기는 방식, (b) 스키마에 `draft: boolean` 필드를 추가해 볼트 안에서 바로 쓰고 `draft: false`로 전환하는 방식, 둘 중 아직 결정 안 됨

## 11. 카테고리/태그 내비게이션 (가장 최근 작업 — **아직 커밋 안 됨**)

Writing 페이지에 태그 기반 좌측 사이드바 내비게이션 추가.

- `src/utils/tags.ts`: 전체 포스트에서 태그별 개수 집계(`getTagCounts`), URL용 슬러그 변환(`slugifyTag`)
- `src/components/CategorySidebar.astro`: "전체" + 태그별 링크(개수 배지 포함), 현재 보고 있는 카테고리 하이라이트. 800px 이하에서는 세로 목록 대신 가로로 wrap되는 칩 형태로 전환
- `src/components/PostList.astro`: 기존 Writing 목록에 있던 카드 UI를 재사용 가능한 컴포넌트로 분리 (Writing 인덱스와 태그별 페이지에서 공용으로 사용)
- `src/layouts/WritingLayout.astro`: 사이드바 + 콘텐츠 영역을 묶는 2단 그리드 레이아웃 (960px, 데스크톱은 `200px 1fr` 그리드, 모바일은 1단으로 축소). 태그 페이지일 때는 `<title>`/description도 태그명에 맞게 동적으로 변경
- `src/pages/writing/tags/[tag].astro`: `getStaticPaths`로 실제 존재하는 태그마다 정적 페이지 생성 (예: `/writing/tags/ai`, `/writing/tags/backend`, `/writing/tags/productivity`) — 클라이언트 JS 필터링이 아니라 빌드 타임에 생성되는 진짜 정적 페이지라 공유 가능한 URL이고 SEO에도 유리함
- 기존 `src/pages/writing/index.astro`는 `WritingLayout` + `PostList`를 조합하는 형태로 단순화됨

라이트/다크 모드, 데스크톱/모바일 모두 스크린샷으로 확인 완료. **현재 포스트가 1개뿐이라 태그당 글이 1개씩만 보이는 상태** — 글이 늘어나면 자동으로 개수가 반영됨.

## 12. 커밋 현황 (다음 세션 시작 시 반드시 확인)

**커밋 완료** (마지막 커밋 `a813a62`, 2026-08-17 00:32 KST):
- 라우트 개편, Home/Writing 리디자인, 다크모드, 소셜 링크, 폰트, 반응형 수정, 읽기 시간, 댓글 추가/제거, 더미 포스트 삭제까지 전부 커밋됨

**아직 커밋 안 됨 (working tree에 남아있는 변경사항)**:
```
M  .gitignore                              ← 사용자가 .obsidian/ 추가 (내 작업 아님)
M  src/pages/writing/index.astro           ← WritingLayout/PostList로 리팩터링
?? src/components/CategorySidebar.astro
?? src/components/PostList.astro
?? src/layouts/WritingLayout.astro
?? src/pages/writing/tags/[tag].astro
?? src/utils/tags.ts
```
→ 카테고리 내비게이션 작업 전체가 미커밋 상태. 다음 세션에서 바로 커밋부터 진행할지, 추가 조정 후 커밋할지 확인 필요.

## 13. 다음 세션 TODO / 열려있는 질문

1. 카테고리 내비게이션 기능 커밋
2. Obsidian 초안(draft) 처리 방식 결정 — 별도 폴더 vs `draft` 필드 추가
3. Notion 글 변환 — 사용자가 구체적인 Notion 페이지 링크를 주면 진행
4. Brunch 푸터 아이콘을 공식 로고로 교체 (에셋 확보 시)
5. `CLAUDE.md`의 목표 스키마(`series`, `level`, `draft`)와 실제 구현 스키마 간 차이 — AppSec 로드맵 작업 시작 전에 정리 필요
6. 댓글 기능 재검토 여부 — public 전용 저장소를 따로 만들지 결정되면 재구현 가능
