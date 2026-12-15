---
title: "Intellij에서 JSP Setting 하기 (Ultimate 버전 기준)"
description: "최종편집일시: 2025년 1월 24일 오후 2:52"
pubDate: '2025-01-22'
tags: []
---
최종편집일시: 2025년 1월 24일 오후 2:52
태그: Java

- Jakarta EE 설정 후 다음과 같이 세팅

![Untitled](./image-01.png)

- Version을 Java EE 8 로 설정 후 “Create” 버튼 클릭

![Untitled](./image-02.png)

- 우측 상단의 “**Edit Configurations**” 클릭

![Untitled](./image-03.png)

- 기본 브라우저를 크롬으로 설정하고 VM options 에서 다음과 같이 적용
    - VM options: `-Dfile.encoding=UTF-8`

![Untitled](./image-04.png)

- Deployment 메뉴에서 Application context를 “/”으로 설정 ⇒ 이렇게 하면 Tomcat Server 실행 시 [http://localhost:8080/](http://localhost:8080/) 이 주소로 접속됨

![Untitled](./image-05.png)
