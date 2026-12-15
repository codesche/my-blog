---
title: "약수의 합"
description: "약수의 합"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12928](https://school.programmers.co.kr/learn/courses/30/lessons/12928)

### 풀이

```java

import java.util.*;

// 프로그래머스 - Lv1
class Solution {
    public int solution(int n) {
        int answer = 0;

        List<Integer> list = new ArrayList<>();
        for (int i = 1; i <= n; i++) {
            if (n % i == 0) {
                list.add(i);
            }
        }

        answer = list.stream().mapToInt(Integer::intValue).sum();

        return answer;
    }
}

```
