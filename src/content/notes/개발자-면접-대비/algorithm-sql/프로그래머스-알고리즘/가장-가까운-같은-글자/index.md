---
title: "가장 가까운 같은 글자"
description: "가장 가까운 같은 글자"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/142086](https://school.programmers.co.kr/learn/courses/30/lessons/142086)

### 풀이

```java
import java.util.*;

class Solution {
    public int[] solution(String s) {
        int length = s.length();
        int[] answer = new int[length];
        
        Map<Character, Integer> map = new HashMap<>();
        
        for (int i = 0; i < length; i++) {
            char ch = s.charAt(i);      // 문자 비교위한 변수 선언
            
            if (map.containsKey(ch)) {
                answer[i] = i - map.get(ch);            // 현재 인덱스 - 이전에 존재했던 인덱스
            } else {
                answer[i] = -1;
            }
            
            map.put(ch, i);
        }
        
        return answer;
    }
}
```
