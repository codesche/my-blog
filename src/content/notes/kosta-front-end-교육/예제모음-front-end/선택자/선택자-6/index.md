---
title: "선택자 6"
description: "선택자 6"
tags: []
---
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CSS6-Selector</title>
    <style>
        a {
            text-decoration: none;
        }

        a:visited {
            color: red;
        }

        a:link {
            color: cornflowerblue;
        }

        a:link::after {
            content: ' new : 'attr(href);
        }

    </style>
</head>
<body>

    <h1>
        <a>test</a>
    </h1>
    <h1>
        <a href="https://www.naver.com">Naver</a>
    </h1>
    <h1>
        <a href="https://www.w3.org">W3C</a>
    </h1>
    <h1>
        <a href="https://www.github.com">Github</a>
    </h1>

</body>
</html>
```
