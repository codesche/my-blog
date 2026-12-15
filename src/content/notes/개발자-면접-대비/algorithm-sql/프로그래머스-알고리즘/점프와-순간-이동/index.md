---
title: "점프와 순간 이동"
description: "점프와 순간 이동"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12980](https://school.programmers.co.kr/learn/courses/30/lessons/12980)

### 풀이

```java
public class Solution {
    public int solution(int n) {
        int ans = 0;

        while (n != 0) {            // n을 0으로 만드는 게 핵심
            if (n % 2 == 0) {
                n /= 2;             // 순간이동
            } else {
                n--;                // 점프
                ans++;
            }
        }

        return ans;
    }
}
```
