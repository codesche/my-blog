# About/Portfolio 페이지 작성 & Cloudflare 이미지 404 해결

날짜: 2026-07-07

## 1. About / Portfolio 페이지 작성

`resume/` 디렉토리의 이력서·포트폴리오 PDF(`하민성_이력서.pdf`, `하민성_포트폴리오.pdf`)를 참고해 두 페이지를 신규 작성했다.

- `src/pages/about.astro` — 경력 요약, 가치관(1일 1커밋, Clean Code/Test), 현재 방향성(AppSec/Secure Backend), 경력 타임라인(휴니버스글로벌 → 디무브 → ACK), 기술 스택, 학력/자격증
- `src/pages/portfolio.astro` — DungeonTalk/MoodBook은 AS-IS → TO-BE → 결과(수치) 구조로, DoDream/Lazier는 Others 섹션에 요약, 하단에 수상 내역 표
- `src/components/Header.astro` — 내비게이션에 Portfolio 링크 추가

원칙:
- 이력서에 없는 수치·내용은 창작하지 않음
- 전화번호, 생년월일, 개인 이메일 등 민감정보는 어떤 페이지에도 노출하지 않음
- 프로젝트에 Tailwind가 아직 설치되어 있지 않아, 기존 `global.css`(Bear Blog 스타일) 컨벤션에 맞춰 스코프드 CSS로 작성

관련 커밋: `235eaff Add about/portfolio pages`

## 2. Cloudflare 배포 이미지 404 문제

### 증상

`about.astro`/`portfolio.astro` 작업 이후 `codesche.com`에 배포된 사이트에서 이미지가 깨지고 404가 발생.

### 원인 조사

1. 로컬에서 `astro build`를 실행하면 이미지가 빌드 시점에 `/_astro/*.webp`로 미리 최적화되어 생성되고, 정상적으로 로드됨을 확인.
2. 실제 배포된 페이지의 HTML을 확인해보니 이미지 태그가 다음과 같이 **런타임 이미지 변환 엔드포인트**를 참조하고 있었음:
   ```
   <img src="/_image?href=%2F_astro%2Fblog-placeholder-3.ijrf8Ohr.jpg&w=1020&h=510&f=webp">
   ```
   해당 URL을 직접 호출하면 `404` 응답.
3. `/_image` 엔드포인트는 Astro가 **SSR(서버 렌더링) 출력 모드**일 때만 존재하는 온디맨드 이미지 변환 라우트로, `astro build`의 static 출력에서는 생성되지 않는다. 즉 배포된 빌드가 `main`의 static 설정과 다른 방식(SSR)으로 만들어지고 있었다는 뜻.
4. git 브랜치를 확인한 결과, `cloudflare-workers-and-pages[bot]`이 리포지토리 연결 시 자동으로 `cloudflare/workers-autoconfig` 브랜치를 생성해 두었고, 이 브랜치에는 `@astrojs/cloudflare` 어댑터(`adapter: cloudflare()`)와 `wrangler.jsonc`(`main: "@astrojs/cloudflare/entrypoints/server"`)가 추가되어 있었다. 이 브랜치가 PR #1로 `main`에 머지되면서(`3248b92 Merge pull request #1 from codesche/cloudflare/workers-autoconfig`) 사이트가 SSR 모드로 전환된 것이 근본 원인.
5. Cloudflare Workers 런타임은 Sharp(네이티브 바이너리)를 지원하지 않기 때문에, `@astrojs/cloudflare` 어댑터의 기본 이미지 서비스가 요청 시점에 이미지 변환을 시도하다 실패 → 404로 이어짐.

### 해결

- `cloudflare/workers-autoconfig` 브랜치 삭제 (원격 브랜치 제거)
- `astro.config.mjs`에서 `@astrojs/cloudflare` 어댑터 제거, static 출력으로 복귀
- `wrangler.jsonc`에서 SSR 관련 설정 제거, static assets만 서빙하도록 단순화:

  ```jsonc
  // Before (SSR)
  {
    "main": "@astrojs/cloudflare/entrypoints/server",
    "assets": { "directory": "./dist", "binding": "ASSETS" }
  }

  // After (static assets only)
  {
    "assets": { "directory": "./dist" }
  }
  ```

- `package.json`에서 `@astrojs/cloudflare` 의존성 제거 (`wrangler`는 static 배포용 CLI로 계속 사용)

관련 커밋:
- `2b7c8e2 Add Cloudflare Workers configuration` (bot이 생성한 SSR 설정 커밋)
- `3248b92 Merge pull request #1 from codesche/cloudflare/workers-autoconfig` (문제가 유입된 지점)
- `065670b fix: remove Cloudflare SSR adapter, revert to static output` (해결 커밋)

수정 후 이미지가 정상적으로 조회됨을 확인.

## 3. 부수적으로 발견 및 정리한 이슈

- `resume/` 디렉토리(이력서·포트폴리오 PDF, 전화번호·생년월일 포함)가 `c1d2865` 커밋에서 git에 커밋되어 있었음을 확인. 저장소는 private이라 즉각적인 외부 노출 위험은 없었지만, PDF를 버전 관리에 포함하는 것은 권장하지 않아 `d85472d 파일 삭제 및 구성 수정` 커밋에서 추적 해제.
- `astro.config.mjs`의 `site` 값을 플레이스홀더(`https://example.com`)에서 실제 커스텀 도메인(`https://codesche.com`)으로 갱신 (같은 커밋).

## 교훈 / 재발 방지

- Cloudflare에 리포지토리를 처음 연결할 때 봇이 자동으로 어댑터/설정 브랜치나 PR을 만들 수 있다는 점을 인지하고, **머지 전 diff를 반드시 확인**할 것. 특히 static 블로그처럼 SSR이 필요 없는 프로젝트에서 어댑터가 섞여 들어가면 이미지 최적화 방식이 통째로 바뀐다.
- 배포 후 이상 증상이 있으면 배포된 HTML의 실제 asset 경로(`/_astro/...` vs `/_image?href=...`)를 확인하는 것이 원인 파악에 빠르다 — 전자는 static 빌드, 후자는 SSR 런타임 변환을 의미한다.
- Cloudflare Workers(static assets)로 배포할 경우 `wrangler.jsonc`에는 `assets.directory`만 있으면 충분하며, `main`(서버 엔트리포인트)이나 어댑터가 없어도 정상 동작한다.
