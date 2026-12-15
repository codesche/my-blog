---
title: "부트 프로젝트 생성 및 확인"
description: "스프링 부트는 내부적으로 hikari를 쓴다."
tags: []
---
- 스프링 부트는 내부적으로 hikari를 쓴다.
(기본적인 설정 → connection pool)
- 기본 설정 → 커넥션 풀 → QWS → 초기 크기 → 타임 아웃

```yaml
spring.datasource.driver-class-name=com.mysql.cj.jdbc.Driver
spring.datasource.url=jdbc:mysql://localhost:3306/apidb?useSSL=false&characterEncoding=UTF-8&serverTimezone=UTC

spring.datasource.username=apidbuser
spring.datasource.password=Apidbuser1234!
```
