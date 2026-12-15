---
title: "평균 구하기"
description: "평균 구하기"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12944](https://school.programmers.co.kr/learn/courses/30/lessons/12944)

### 풀이

```java
import java.util.Arrays;

class Solution {
    public double solution(int[] arr) {
        double answer = 0;
        
        answer = Arrays.stream(arr).average().orElse(0);
        
        return answer;
    }
}
```
