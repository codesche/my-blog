---
title: "테스트와 DI (2)"
description: "테스트용 협력자(Collaborator)/의존 오브젝트를 테스트 대상에 직접 주입하고 테스트"
pubDate: '2025-01-24'
tags: []
---
### 수동 DI를 이용하는 테스트

- 테스트용 협력자(Collaborator)/의존 오브젝트를 테스트 대상에 직접 주입하고 테스트

### 스프링 DI를 이용하는 테스트

- 테스트용 협력자(Collaborator)/의존 오브젝트를 스프링의 구성 정보를 이용해서 지정하고 컨테이너로부터 테스트 대상을 가져와서 테스트
    - @ContextConfiguration
    - @AutoWired
