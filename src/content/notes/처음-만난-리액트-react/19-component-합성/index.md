---
title: "19. Component 합성"
description: "컴포넌트 합성은 여러 개의 컴포넌트를 합쳐서 하나의 컴포넌트를 만드는 것이다."
pubDate: '2025-01-24'
tags: []
---
### Component 합성

- 컴포넌트 합성은 여러 개의 컴포넌트를 합쳐서 하나의 컴포넌트를 만드는 것이다.
- 리액트에서는 Component 안에 또 다른 Component를 쓸 수 있다.
- 복잡한 화면을 여러 개의 Component로 나눠서 구현 가능

![](./image-01.png)

![](./image-02.png)

### Component 추출

- 잘 활용하면 재사용성이 좋아진다.
- 개발 속도도 엄청 향상된다.
- 예제 코드

![](./image-03.png)

- Avatar 추출하기

![](./image-04.png)

- 추출된 Avatar

![](./image-05.png)

- UserInfo 추출하기

![](./image-06.png)

![](./image-07.png)

![](./image-08.png)

- 추출 후 모습

![](./image-09.png)
