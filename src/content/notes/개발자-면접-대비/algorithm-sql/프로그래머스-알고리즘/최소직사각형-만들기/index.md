---
title: "최소직사각형 만들기"
description: "최소직사각형 만들기"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/86491](https://school.programmers.co.kr/learn/courses/30/lessons/86491)

### 풀이

```java
class Solution {
    public int solution(int[][] sizes) {
        int maxW = 0;
        int maxH = 0;

        for (int i = 0; i < sizes.length; i++) {
            int width = Math.max(sizes[i][0], sizes[i][1]);
            int height = Math.min(sizes[i][0], sizes[i][1]);

            maxW = Math.max(maxW, width);
            maxH = Math.max(maxH, height);
        }
        
        return maxW * maxH;
    }
}
```
