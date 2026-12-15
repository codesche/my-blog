---
title: "다음 큰 숫자"
description: "다음 큰 숫자"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12911](https://school.programmers.co.kr/learn/courses/30/lessons/12911)

### 풀이

```java
class Solution {
    public int solution(int n) {
        int currentCount = Integer.bitCount(n);
        
        while (true) {
            n++;
            int nextCount = Integer.bitCount(n);
            
            if (currentCount == nextCount) {
                break;
            }
        }
        
        return n;
    }
}
```
