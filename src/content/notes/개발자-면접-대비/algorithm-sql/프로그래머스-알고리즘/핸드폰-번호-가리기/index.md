---
title: "핸드폰 번호 가리기"
description: "핸드폰 번호 가리기"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12948](https://school.programmers.co.kr/learn/courses/30/lessons/12948)

### 풀이

```java
class Solution {
    public String solution(String phone_number) {
        StringBuilder sb = new StringBuilder();
        int length = phone_number.length();
        
        sb.append("*".repeat(length - 4));
        sb.append(phone_number.substring((length - 4), length));
        
        return sb.toString();
    }
}
```
