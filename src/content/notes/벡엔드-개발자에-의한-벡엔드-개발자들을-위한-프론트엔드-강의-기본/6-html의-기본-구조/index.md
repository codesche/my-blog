---
title: "6. HTML의 기본 구조"
description: "웹 브라우저와 HTML"
pubDate: '2025-01-24'
tags: []
---
- 웹 브라우저와 HTML
    - 개발자 도구 (F12)
- HTML은 태그로 이루어져 있다.
    - form, input - 이름
    - action, method - 속성
    - “./article”, “post” - 값
    
    ```jsx
    <form action="./article" method="post">
    		<input type="text" name="title">
    		<input type="text" name="content">
    </form>
    ```
    
- HTML 문서의 기본 구조

```html
<html>
	<head>
	</head>
	<body>
	</body>
</html>
```

```html
<!DOCTYPE html>
<html>
	<head>
	</head>
	<body>
	</body>
</html>
```

- 주석

```html
<!-- 이 부분은 주석입니다. -->
```
