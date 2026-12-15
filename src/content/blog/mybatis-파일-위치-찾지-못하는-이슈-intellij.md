---
title: "Mybatis 파일 위치 찾지 못하는 이슈 (Intellij)"
description: "인텔리제이에서는 Mybatis 파일 구성할 때 반드시 java 폴더 아래에 resources 폴더에 패키지를 만들고 그 패키지 안에 xml과 properties 파일을 생성해두어야 내부 코드가 정상적으로 작동된다."
pubDate: '2025-01-22'
tags: ["Java"]
---
인텔리제이에서는 Mybatis 파일 구성할 때 반드시 java 폴더 아래에 resources 폴더에 패키지를 만들고 그 패키지 안에 xml과 properties 파일을 생성해두어야 내부 코드가 정상적으로 작동된다.

아래 그림과 같이 resources 폴더 하단에 [com.news](http://com.news) 패키지를 만든 후 하위 패키지를 생성하여 jdbc.properties, mybatis-config.xml 을 구성해주어야 한다!!!

![Untitled](./assets/mybatis-파일-위치-찾지-못하는-이슈-intellij/image-01.png)

필자가 mybatis 를 활용한 예제 코드를 작성하여 서버 실행을 해본 결과 아래 이미지의 ssf 값이 계속 null로 반환되는 문제가 있었는데 알고보니 폴더 경로가 잘못되어서 발생한 문제였다. 위 그림처럼 폴더를 구성해주어야 해당 코드가 정상적으로 동작하는 모습을 확인할 수 있었다.
(에러 화면을 미처 캡처하지 못한 게 아쉽다!)

![Untitled](./assets/mybatis-파일-위치-찾지-못하는-이슈-intellij/image-02.png)

정상적으로 출력된 화면

![Untitled](./assets/mybatis-파일-위치-찾지-못하는-이슈-intellij/image-03.png)
