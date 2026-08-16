// Place any global data in this file.
// You can import this data from anywhere in your site by using the `import` keyword.

export const SITE_TITLE = 'codesche Dev Blog';
export const SITE_DESCRIPTION = 'Welcome to my website!';

// Giscus (GitHub Discussions 기반 댓글) 설정
// 1. 댓글에 쓸 저장소는 public이어야 합니다 (현재 codesche/my-blog는 private으로 보입니다).
// 2. 그 저장소의 Settings > General > Features에서 Discussions를 켭니다.
// 3. https://github.com/apps/giscus 에서 giscus 앱을 해당 저장소에 설치합니다.
// 4. https://giscus.app 에서 저장소를 입력하면 repo-id와 category-id를 발급해 줍니다.
// 5. 아래 두 값을 발급받은 값으로 채워 넣으면 댓글 위젯이 자동으로 활성화됩니다.
export const GISCUS_REPO = 'codesche/my-blog';
export const GISCUS_REPO_ID = '';
export const GISCUS_CATEGORY = 'Comments';
export const GISCUS_CATEGORY_ID = '';
