---
title: "수박수박수박수박수박수?"
description: "수박수박수박수박수박수?"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12922](https://school.programmers.co.kr/learn/courses/30/lessons/12922)

### 풀이

```java
class Solution {
    public String solution(int n) {
        StringBuilder sb = new StringBuilder();
        
        for (int i = 0; i < n; i++) {
            sb.append((i % 2 == 0) ? "수" : "박");
        }
        
        return sb.toString();
    }
}
```
