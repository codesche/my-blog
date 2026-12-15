---
title: "문자열 내 p와 y의 개수"
description: "문자열 내 p와 y의 개수"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12916](https://school.programmers.co.kr/learn/courses/30/lessons/12916)

### 풀이

```java
class Solution {
    boolean solution(String s) {    
        s = s.toUpperCase();        // 대소문자 구분 x
        
        int ps = s.length() - s.replace("P", "").length();        // p를 빈칸 처리
        int ys = s.length() - s.replace("Y", "").length();        // y를 빈칸 처리

        return ps == ys;
    }
}
```

```java
import java.util.stream.*;

class Solution {
    boolean solution(String s) {
        long pCount = s.chars()
                    .map(Character::toUpperCase)
                    .filter(c -> c == 'P')
                    .count();
        
        long yCount = s.chars()
                    .map(Character::toUpperCase)
                    .filter(c -> c == 'Y')
                    .count();
        
        return pCount == yCount;
    }
}
```
