---
title: "두 정수 사이의 합"
description: "두 정수 사이의 합"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12912](https://school.programmers.co.kr/learn/courses/30/lessons/12912)

### 풀이

```java
class Solution {
    public long solution(int a, int b) {
        long answer = 0;
        
        // a > b, b > a, a == b
        if (a > b) {
            for (int i = b; i <= a; i++) {
                answer += i;
            }
        } else if (a < b) {
            for (int i = a; i <= b; i++) {
                answer += i;
            }
        } else {
            answer = a;
        }
        
        return answer;
    }
}
```

### Stream을 활용한 풀이

```java
import java.util.stream.*;

class Solution {
    public long solution(int a, int b) {
        return IntStream.rangeClosed(Math.min(a, b), Math.max(a, b))
                        .asLongStream()         // 결과를 long으로 합산하기 위함
                        .sum();
    }
}
```

```java
import java.util.stream.*;

class Solution {
    public long solution(int a, int b) {
        return LongStream.rangeClosed(Math.min(a, b), Math.max(a, b)).sum();
    }
}
```
