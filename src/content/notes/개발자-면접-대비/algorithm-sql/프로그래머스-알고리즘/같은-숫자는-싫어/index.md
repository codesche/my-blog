---
title: "같은 숫자는 싫어"
description: "같은 숫자는 싫어"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12906](https://school.programmers.co.kr/learn/courses/30/lessons/12906)

### 풀이

```java
import java.util.*;

public class Solution {
    public int[] solution(int[] arr) {
        Stack<Integer> stack = new Stack<>();
        
        for (int num : arr) {
            if (stack.isEmpty()) {
                stack.add(num);
            } else {
                if (num == stack.peek()) {
                    continue;
                } else {
                    stack.add(num);
                }
            }
        }
        
        int size = stack.size();
        
        int[] answer = new int[size];
        for (int i = size - 1; i >= 0; i--) {
            answer[i] = stack.pop();
        }
        
        return answer;
    }
}
```
