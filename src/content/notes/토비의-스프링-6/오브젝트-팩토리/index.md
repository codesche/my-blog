---
title: "오브젝트 팩토리"
description: "Client는 두 개의 관심사를 가지고 있다. ⇒ 분리가 필요함"
pubDate: '2025-01-24'
tags: []
---
![Untitled](./image-01.png)

- Client는 두 개의 관심사를 가지고 있다. ⇒ 분리가 필요함
- 웹 같은 경우 해당 Client가 컨트롤러가 될 수도 있다.
- 관심사 분리 - 다음과 같이 분리한다.
- Client가 사용할 PaymentService를 얻어온다. (ObjectFactory 생성)

![Untitled](./image-02.png)
