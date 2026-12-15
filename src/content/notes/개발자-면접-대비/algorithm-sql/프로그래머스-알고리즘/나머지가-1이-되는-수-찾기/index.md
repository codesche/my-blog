---
title: "나머지가 1이 되는 수 찾기"
description: "두 번째 풀이 - stream 활용"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/87389](https://school.programmers.co.kr/learn/courses/30/lessons/87389)

### 풀이

- 첫 번째 풀이

```java
class Solution {
    public int solution(int n) {
        int answer = 0;
        
        for (int i = 1; i < n; i++) {
            if (n % i == 1) {
                answer = i;
                break;                      // 제일 작은 수를 찾으면 빠져 나온다.
            }
        }
        
        return answer;
    }
}
```

- 두 번째 풀이 - stream 활용
    - 첫 번째보다 시간은 더 걸리지만 이런 방법도 있음

```java
import java.util.stream.*;

class Solution {
    public int solution(int n) {
        return IntStream.range(1, n)
                        .filter(i -> n % i == 1)
                        .findFirst()            // 최솟값을 찾기
                        .orElse(0);             // 조건을 만족하는 수가 없으면 0 반환
    }
}
```
