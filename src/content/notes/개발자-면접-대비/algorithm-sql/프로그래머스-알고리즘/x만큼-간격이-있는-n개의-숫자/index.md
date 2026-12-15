---
title: "x만큼 간격이 있는 n개의 숫자"
description: "x만큼 간격이 있는 n개의 숫자"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12954](https://school.programmers.co.kr/learn/courses/30/lessons/12954)

### 풀이

```java
// 프로그래머스 - x만큼 간격이 있는 n개의 숫자 (Lv1)
class Solution {
    public long[] solution(int x, int n) {
        long[] answer = new long[n];
        long num = x;
        for (int i = 0; i < n; i++) {
            answer[i] = num;

            if (i == n - 1) {
                break;
            }

            num += x;
        }

        return answer;
    }
}

```
