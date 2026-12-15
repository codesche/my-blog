---
title: "두 개 뽑아서 더하기"
description: "두 개 뽑아서 더하기"
tags: []
---
링크

[https://school.programmers.co.kr/learn/courses/30/lessons/68644](https://school.programmers.co.kr/learn/courses/30/lessons/68644)

### 풀이

```jsx
import java.util.*;

class Solution {
    public int[] solution(int[] numbers) {
        HashSet<Integer> set = new HashSet<>();

        for (int i = 0; i < numbers.length; i++) {
            for (int j = i + 1; j < numbers.length; j++) {
                set.add(numbers[i] + numbers[j]);
            }
        }

        // list -> array로 변환 (stream 선언 -> 정렬 -> int 변환 -> 배열로 변환)
        return set.stream().sorted().mapToInt(Integer::intValue).toArray();
    }
}
```
