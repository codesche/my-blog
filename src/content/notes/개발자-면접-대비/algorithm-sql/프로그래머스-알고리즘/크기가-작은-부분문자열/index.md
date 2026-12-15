---
title: "크기가 작은 부분문자열"
description: "크기가 작은 부분문자열"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/147355](https://school.programmers.co.kr/learn/courses/30/lessons/147355)

### 풀이

```java
class Solution {
    public int solution(String t, String p) {
        int answer = 0;
        int length = t.length() - p.length() + 1;
        
        for (int i = 0; i < length; i++) {
            if (Long.parseLong(t.substring(i, i + p.length())) <= Long.parseLong(p)) {
                answer++;
            }
        }
        
        return answer;
    }
}
```
