---
title: "올바른 괄호"
description: "올바른 괄호"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12909](https://school.programmers.co.kr/learn/courses/30/lessons/12909)

### 풀이

```java
import java.util.Stack;

class Solution {
    boolean solution(String s) {
        Stack<Character> stack = new Stack<>();
        int len = s.length();
        
        for (int i = 0; i < len; i++) {
            if (s.charAt(i) == '(') {
                stack.push('(');
            } else if (s.charAt(i) == ')') {
                // 반복문이 끝나기도 전에 비어있으면 올바른 괄호 만족 x
                if (stack.isEmpty()) {      
                    return false;
                }
                stack.pop();
            }
        }
        
        // 스택이 비어있는지 여부 확인 (비어 있으면 true, 아니면 false)
        return stack.isEmpty();
    }
}
```
