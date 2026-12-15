---
title: "Batch 구조 설계 (1)"
description: "배치 구조 설계 (Step)"
pubDate: '2025-01-24'
tags: []
---
- 배치 구조 설계 (Step)
    - 알람 job
    - 순차적으로 정의된 작업을 캡슐화

![](./image-01.png)

- chunk 기반의 step

![](./image-02.png)

- Job
    - JobRepository는 기본적으로 RDB를 활용

![](./image-03.png)

- JobRepository

![](./image-04.png)
