---
title: "Batch 구조 설계 (2)"
description: "이용권 만료 - chunk 방식 활용 (Reader / Writer)"
pubDate: '2025-01-24'
tags: []
---
- 이용권 만료 - chunk 방식 활용 (Reader / Writer)

![](./image-01.png)

- 이용권 일괄 지급

![](./image-02.png)

- 예약 수업 전 알람 - 다중 스레드 chunk를 사용하는 방식

![](./image-03.png)

- 수업 종료 후 이용권 차감

![](./image-04.png)

- 통계 데이터 생성

![](./image-05.png)

- git flow 방식
    - github 참고 주소
        - https://github.com/kjs92980/pass-batch-starter
        - https://github.com/kjs92980/pass-batch

![](./image-06.png)
