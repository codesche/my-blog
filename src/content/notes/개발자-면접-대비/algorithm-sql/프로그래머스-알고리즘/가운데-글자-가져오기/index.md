---
title: "가운데 글자 가져오기"
description: "가운데 글자 가져오기"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12903](https://school.programmers.co.kr/learn/courses/30/lessons/12903)

### 풀이

```java
class Solution {
    public String solution(String s) {
        StringBuilder sb = new StringBuilder();
        int length = s.length();
        
        if (length % 2 == 0) {      // 짝수
            sb.append(s.substring((length / 2) - 1, (length / 2) + 1));
        } else {        // 홀수
            sb.append(s.charAt(length / 2));
        }
        
        return sb.toString();
    }
}
```
