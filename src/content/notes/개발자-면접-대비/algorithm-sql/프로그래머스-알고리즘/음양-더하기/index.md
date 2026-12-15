---
title: "음양 더하기"
description: "음양 더하기"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/76501](https://school.programmers.co.kr/learn/courses/30/lessons/76501)

### 풀이

```java
class Solution {
    public int solution(int[] absolutes, boolean[] signs) {
        int answer = 0;
        
        int idx = 0;
        for (int number : absolutes) {
            if (!signs[idx++]) {
                answer -= number;
            } else {
                answer += number;
            }
        }
        
        return answer;
    }
}
```
