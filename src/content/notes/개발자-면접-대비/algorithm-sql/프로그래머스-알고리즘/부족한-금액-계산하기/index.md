---
title: "부족한 금액 계산하기"
description: "부족한 금액 계산하기"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/82612](https://school.programmers.co.kr/learn/courses/30/lessons/82612)

### 풀이

```java
class Solution {
    public long solution(int price, int money, int count) {
        long answer = 0;
        long total = 0;
        
        for (int i = 1; i < count + 1; i++) {
            total += (long) price * i;
        }
        
        if (total > money) {
            answer = total - money;
        }

        return answer;
    }
}
```
