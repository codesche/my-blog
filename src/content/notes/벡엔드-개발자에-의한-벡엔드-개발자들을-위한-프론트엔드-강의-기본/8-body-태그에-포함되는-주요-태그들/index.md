---
title: "8. body 태그에 포함되는 주요 태그들"
description: "script 태그 - 웹 페이지에 JavaScript 코드를 넣을  수 있음"
pubDate: '2025-01-24'
tags: []
---
- 코드
    
    ```html
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>타이틀 화면</title>
        <link rel="stylesheet" href="style.css">
    </head>
    <body>
    안녕하세요 <span class="custom-style">개발자 codesche</span> 입니다.
    <a href="https://www.inflearn.com/">인프런</a>
    </body>
    </html>
    ```
    

- 결과

![Untitled](./image-01.png)

- 새 창으로 열기

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>타이틀 화면</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
안녕하세요 <span class="custom-style">개발자 codesche</span> 입니다.
<!--<a href="https://www.inflearn.com/">인프런</a>-->
<!-- 새 창으로 열기 -->
<a href="https://www.inflearn.com/" target="_blank">인프런</a>

</body>
</html>
```

![Untitled](./image-02.png)

- img 태그

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>타이틀 화면</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
안녕하세요 <span class="custom-style">개발자 codesche</span> 입니다.
<!--<a href="https://www.inflearn.com/">인프런</a>-->
<!-- 새 창으로 열기 -->
<a href="https://www.inflearn.com/" target="_blank">인프런</a>
<img src="https://cdn.inflearn.com/assets/brand/logo.png">
</body>
</html>
```

![Untitled](./image-03.png)

- script 태그 - 웹 페이지에 JavaScript 코드를 넣을  수 있음

```html
<script>
    console.log('로그 찍기');
</script>
```

![Untitled](./image-04.png)

![Untitled](./image-05.png)
