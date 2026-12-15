---
title: "하샤드 수"
description: "하샤드 수"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12947](https://school.programmers.co.kr/learn/courses/30/lessons/12947)

### 풀이

```java
class Solution {
    public boolean solution(int x) {
        boolean answer = true;
        
        // 문자열 변환
        String str = String.valueOf(x);
        
        // 문자 배열
        char[] arr = str.toCharArray();
        int total = 0;
        for (char num : arr) {
            total += num - '0';
        }
        
        answer = (x % total == 0 ? true : false);
        
        return answer;
    }
}
```
