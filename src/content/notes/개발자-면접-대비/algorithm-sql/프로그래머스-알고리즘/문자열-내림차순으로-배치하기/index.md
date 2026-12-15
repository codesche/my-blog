---
title: "문자열 내림차순으로 배치하기"
description: "문자열 내림차순으로 배치하기"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12917](https://school.programmers.co.kr/learn/courses/30/lessons/12917)

### 풀이

```java
import java.util.*;

class Solution {
    public String solution(String s) {
        StringBuilder sb = new StringBuilder();
        char[] arr = new char[s.length()];
        
        int idx = 0;
        for (char c : s.toCharArray()) {
            arr[idx++] = c;
        }
        
        Arrays.sort(arr);
        for (char ch : arr) {
            sb.append(ch);
        }
        
        return sb.reverse().toString();
    }
}
```
