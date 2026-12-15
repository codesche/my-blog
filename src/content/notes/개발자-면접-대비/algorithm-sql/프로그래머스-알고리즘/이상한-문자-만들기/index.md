---
title: "이상한 문자 만들기"
description: "이상한 문자 만들기"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12930](https://school.programmers.co.kr/learn/courses/30/lessons/12930)

### 풀이

```java
class Solution {
     public String solution(String s) {
        StringBuilder sb = new StringBuilder();
        int idx = 0;

        for (char c : s.toCharArray()) {
            if (c == ' ') {
                sb.append(" ");
                idx = 0;
            } else {
                sb.append((idx % 2 == 0) ? 
                Character.toUpperCase(c) : Character.toLowerCase(c));
                idx++;
            }
        }
        return sb.toString();
    }
}
```
