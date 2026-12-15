---
title: "멀리 뛰기"
description: "멀리 뛰기"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12914](https://school.programmers.co.kr/learn/courses/30/lessons/12914)

### 풀이

```java
// 1개일 때는 1개, 2개일 때는 2개, 3개일 때는 3개, 4개일 때는 5개
class Solution {
    public long solution(int n) {
        long[] dp = new long[n + 2];
        /* 3가지 요소의 값은 확실함 */
        dp[0] = 0;
        dp[1] = 1;
        dp[2] = 2;
        
        for (int i = 3; i <= n; i++) {
            dp[i] = (dp[i - 1] + dp[i - 2]) % 1234567;
        }
        
        return dp[n];
    }
}
```
