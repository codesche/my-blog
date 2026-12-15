---
title: "나누어 떨어지는 숫자 배열"
description: "나누어 떨어지는 숫자 배열"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12910](https://school.programmers.co.kr/learn/courses/30/lessons/12910)

### 풀이

```java
import java.util.*;

class Solution {
    public List<Integer> solution(int[] arr, int divisor) {
        List<Integer> numberList = new ArrayList<>();
        
        for (int number : arr) {
            if (number % divisor == 0) {
                numberList.add(number);
            }
        }
        
        if (numberList.isEmpty()) {
            numberList.add(-1);
        }
        
        // 오름차순 정렬
        Collections.sort(numberList);
        
        return numberList;
    }
}
```
