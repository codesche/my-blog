---
title: "서울에서 김서방 찾기"
description: "서울에서 김서방 찾기"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12919](https://school.programmers.co.kr/learn/courses/30/lessons/12919)

### 풀이

```java
class Solution {
    public String solution(String[] seoul) {
        StringBuilder sb = new StringBuilder();
        
        int idx = 0;
        for (String str : seoul) {
            if (str.contains("Kim")) {
                sb.append("김서방은").append(" ").append(idx).append("에 있다");
            }
            idx++;
        }
        
        return sb.toString();
    }
}
```
