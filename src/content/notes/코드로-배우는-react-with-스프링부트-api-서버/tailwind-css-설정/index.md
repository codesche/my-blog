---
title: "Tailwind CSS 설정"
description: "VSC 터미널에 tailwind css 설치"
pubDate: '2025-01-24'
tags: []
---
**참고링크:**
[https://tailwindcss.com/docs/installation](https://tailwindcss.com/docs/installation)

- VSC 터미널에 tailwind css 설치

```bash
npm install -D tailwindcss
npx tailwindcss init
```

- taliwind.config.js의 content를 다음과 같이 설정

```jsx
/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./src/**/*.{js,jsx,ts,tsx}"],
  theme: {
    extend: {},
  },
  plugins: [],
}
```

- src 폴더의 index.css 를 다음과 같이 설정

```css
@tailwind base;
@tailwind components;
@tailwind utilities;
```

- app.js를 수정한다.

```jsx
function App() {
  return (
	  // tailwind 문법 활용
    <div className="text-4xl font-extrabold m-2 p-3 bg-green-500">
        Hello World
    </div>
  );
}

export default App;
```
