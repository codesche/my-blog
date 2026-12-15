---
title: "관계설정 책임의 분리"
description: "PaymentService - ExRateProvider, WebApiExRateProvider 의존"
pubDate: '2025-01-24'
tags: []
---
- PaymentService - ExRateProvider, WebApiExRateProvider 의존
    - new WebApiExRateProvider ⇒ 관계설정 책임의 분리라고 말한다.
    - PaymentService를 수정하지 않고 재사용할 수 있는 방법
        - 앞에 하나를 더 만들면 된다.
        (Client → PaymentService …)
        - 런타임 의존관계를 앞으로 옮긴다.

![Untitled](./image-01.png)
