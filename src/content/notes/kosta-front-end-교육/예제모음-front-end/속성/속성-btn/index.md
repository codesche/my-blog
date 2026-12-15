---
title: "속성 + btn"
description: "속성 + btn"
tags: []
---
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>css_btn</title>
    <style>
        #btn {
            margin: 50px;
            background-color: orangered;
            width: 250px;
            height: 150px;
            border: 20px solid #dddddd;

            /* 전체적으로 이벤트 적용됨 */
            border-radius: 40px;
        }

        #btn>a {
            display: block;
            height: 150px;
            color: #FFFFFF;
            text-decoration: none;
            cursor: pointer;

            text-align: center;
            line-height: 150px;
            
            font-size: 48px;
            font-style: italic;
            font-weight: bold;
        }

        .fs-32 {font-size: 32px;}
        .fs-2m {font-size: 2em;}
        .fs-lg {font-size: large;}
        .fs-sm {font-size: small;}

        .font_gs {font-family: '궁서체';}

        /* a:hover {
            background-color: blueviolet;
            color:azure
        } */

        #btn:hover {
            background-color: cadetblue;
        }
    </style>
</head>
<body>
    <h3 class="fs-32 font_gs">안녕하세요</h3>
    <h3 class="fs-2m">안녕하세요</h3>
    <h3 class="fs-lg">안녕하세요</h3>
    <h3 class="fs-sm">안녕하세요</h3>

    <div id="btn">
        <a>click</a>
    </div>
</body>
</html>
```
