---
title: "없는 숫자 더하기"
description: "없는 숫자 더하기"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/86051](https://school.programmers.co.kr/learn/courses/30/lessons/86051)

### 풀이

```java
class Solution {
    public int solution(int[] numbers) {
        int answer = 0;
        
        int[] arr = new int[10];
        for (int i = 0; i < numbers.length; i++) {
            arr[numbers[i]]++;    
        }
        
        for (int idx = 0; idx < arr.length; idx++) {
            if (arr[idx] == 0) {
                answer += idx;
            }
        }
        
        return answer;
    }
}
```
