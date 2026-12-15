---
title: "속성 1"
description: "속성 1"
tags: []
---
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>css_attr1</title>
    <style>
        /* % 사이즈 */
        p:nth-child(1) {}
        p:nth-child(2) {
            /* font-size: 100%; */
            /* font-size: 1em; */
            /* 국내에서는 px를 주로 사용 */
            font-size: 16px;
        }
        p:nth-child(3) {
            /* font-size: 150%; */
            /* font-size: 1.5em; */
            font-size: 24px;
        }
        p:nth-child(4) {
            /* font-size: 200%; */
            /* font-size: 2em; */
            font-size: 32px;
        }
    </style>
</head>
<body>
    <p>test 1</p>
    <p>test 2</p>
    <p>test 3</p>
    <p>test 4</p>
    <p>test 5</p>
</body>
</html>
```
