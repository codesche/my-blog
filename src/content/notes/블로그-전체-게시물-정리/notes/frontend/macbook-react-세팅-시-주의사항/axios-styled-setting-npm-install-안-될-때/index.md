---
title: "axios, styled setting + npm install 안 될 때"
description: "React 프로젝트 생성시 sudo를 꼭 붙여준다\\"
tags: []
---
소유자: 하민성

!주의

- React 프로젝트 생성시 sudo를 꼭 붙여준다\
    ```jsx
    sudo npx create-react-app [프로젝트명]
    ```
    
- axios 추가 - package.json\
    ```
    dependencies": {
        "@testing-library/jest-dom": "^5.16.5",
        "@testing-library/react": "^13.4.0",
        "@testing-library/user-event": "^13.5.0",
        "axios": "^1.1.3",
        "react": "^18.2.0",
        "react-dom": "^18.2.0",
        "react-scripts": "5.0.1",
        "web-vitals": "^2.1.4"
      },
    ```
    
- styled-component setting - package.json\
    ```
     "react-dom": "^18.3.1",
     "react-scripts": "5.0.1",
     "styled-components": "^5.3.11",
    ```
    
- npm install 안 될 때
([https://velog.io/@ddudii/맥북에서-권한-오류로-npm-설치-안될때](https://velog.io/@ddudii/%EB%A7%A5%EB%B6%81%EC%97%90%EC%84%9C-%EA%B6%8C%ED%95%9C-%EC%98%A4%EB%A5%98%EB%A1%9C-npm-%EC%84%A4%EC%B9%98-%EC%95%88%EB%90%A0%EB%95%8C))
    
    ```
    // 해당 명령어 실행하기
    sudo chown -R $(whoami) ~/.npm
    sudo chown -R $(whoami) /usr/local/lib/node_modules
    ```
    
    ![Untitled](./image-01.png)
