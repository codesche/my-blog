---
title: "문자열 다루기 기본"
description: "문자열 다루기 기본"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12918](https://school.programmers.co.kr/learn/courses/30/lessons/12918)

### 풀이

```java
class Solution {
    public boolean solution(String s) {
        boolean answer = true;
        int length = s.length();
        
        int count = 0;
        for (char c : s.toCharArray()) {
            if (Character.isDigit(c)) {
                count++;
            }
        }
        
        if (count == length && (length == 4 || length == 6)) {
            answer = true;
        } else {
            answer = false;
        }
        
        return answer;
    }
}
```
