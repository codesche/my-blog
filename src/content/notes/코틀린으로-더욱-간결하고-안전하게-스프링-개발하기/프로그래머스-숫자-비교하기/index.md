---
title: "[프로그래머스] 숫자 비교하기"
description: "삼항 연산자를 활용하여 해결한다."
pubDate: '2025-03-08'
tags: ["Kotlin Algorithm"]
---

### 문제

[https://school.programmers.co.kr/learn/courses/30/lessons/120807?language=kotlin](https://school.programmers.co.kr/learn/courses/30/lessons/120807?language=kotlin) 

### 해결 방법

- 삼항 연산자를 활용하여 해결한다.

### 코드

```kotlin
class Solution {
    fun solution(num1: Int, num2: Int): Int {
        return if (num1 == num2) 1 else -1
    }
}
```
