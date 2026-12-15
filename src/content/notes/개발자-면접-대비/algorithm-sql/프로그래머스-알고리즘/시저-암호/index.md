---
title: "시저 암호"
description: "시저 암호"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12926](https://school.programmers.co.kr/learn/courses/30/lessons/12926)

### 풀이

```java
class Solution {
    public String solution(String s, int n) {
        StringBuilder sb = new StringBuilder();
        
        for (char c : s.toCharArray()) {
            if (c == ' ') {
                sb.append(' ');
            } else {
                sb.append(push(c, n));
            }
        }
        
        return sb.toString();
    }
    
    public char push(char c, int n) {
        // 대소문자 구분하여 기준점 정하기
        int offset = Character.isUpperCase(c) ? 'A' : 'a';
        
        // 위치 구하기
        int position = c - offset;
        
        // 실제 미는만큼의 거리 계산
        position = (position + n) % ('Z' - 'A' + 1); 
        return (char) (offset + position);
    }

}
```
