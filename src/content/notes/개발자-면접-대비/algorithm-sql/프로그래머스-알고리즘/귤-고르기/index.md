---
title: "귤 고르기"
description: "귤 고르기"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/138476](https://school.programmers.co.kr/learn/courses/30/lessons/138476)

### 풀이

```java
import java.util.*;

class Solution {
    public int solution(int k, int[] tangerine) {
        int answer = 0;
        Map<Integer, Integer> map = new HashMap<>();        // 크기별 귤 분류
        
        for (int tanger : tangerine) {
            map.put(tanger, map.getOrDefault(tanger, 0) + 1);
        }
        
        // 귤 크기를 담은 리스트 생성 (map의 key)
        List<Integer> list = new ArrayList<>(map.keySet());
        
        // 귤 개수별 내림차순 정렬
        list.sort(((o1, o2) -> map.get(o2) - map.get(o1)));
        
        // k의 개수만큼 상자에 담기
        for (Integer i : list) {
            if (k <= 0) break;
            
            answer++;
            k -= map.get(i);
        }
        
        return answer;
    }
}
```
