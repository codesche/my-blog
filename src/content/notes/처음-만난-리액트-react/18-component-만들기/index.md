---
title: "18. Component 만들기"
description: "함수 컴포넌트 개선 → Hook"
pubDate: '2025-01-24'
tags: []
---
![](./image-01.png)

- 함수 컴포넌트 개선 → Hook
- 리액트 개발 시 거의 Hook을 사용

### Function Component

- React의 컴포넌트는 일종의 함수 (함수 컴포넌트)

![](./image-02.png)

### Class Component

- 함수 컴포넌트와 비교했을 때 몇 가지 추가적인 기능이 있음 (추후 다룰 예정)
- 위 상단의 함수 컴포넌트 기능과 동일하나 구현 방식이 다름

![](./image-03.png)

### Component 이름

- Component 이름은 항상 대문자로 시작해야 한다.

![](./image-04.png)

### Component 렌더링

- 실제로 컴포넌트가 화면에 렌더링 되는 것은 아님
- 컴포넌트로부터 엘리먼트를 만들어야 렌더링이 가능

![](./image-05.png)

![](./image-06.png)
