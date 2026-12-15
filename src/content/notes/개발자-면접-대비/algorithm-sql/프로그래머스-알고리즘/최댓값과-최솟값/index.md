---
title: "최댓값과 최솟값"
description: "최댓값과 최솟값"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12939](https://school.programmers.co.kr/learn/courses/30/lessons/12939)

### 풀이

```java
class Solution {
    public String solution(String s) {
        String[] strArray = s.split(" ");
        StringBuilder sb = new StringBuilder();
        int min = Integer.MAX_VALUE;
        int max = Integer.MIN_VALUE;
        
        for (String str : strArray) {
            int num = Integer.parseInt(str);        // 정수형 변환
            min = Math.min(num, min);               // 최솟값 비교
            max = Math.max(num, max);               // 최댓값 비교
        }
        
        sb.append(min).append(" ").append(max);
        
        return sb.toString();
    }
}
```
