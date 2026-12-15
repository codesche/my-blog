---
title: "콜라 문제"
description: "콜라 문제"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/132267](https://school.programmers.co.kr/learn/courses/30/lessons/132267)

### 풀이

```java
class Solution {
    public int solution(int a, int b, int n) {
        int answer = 0;
        int cola = 0;
        int leftover = 0;
        
        while (n >= a) {
            cola = (n / a) * b;
            leftover = n % a;
            
            answer += cola;
            n = leftover + cola;
        }
        
        return answer;
    }
}
```
