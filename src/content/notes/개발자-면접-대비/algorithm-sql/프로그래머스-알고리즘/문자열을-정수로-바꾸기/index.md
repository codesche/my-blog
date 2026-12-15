---
title: "문자열을 정수로 바꾸기"
description: "이렇게 푸는 방법도 있음 - 참고"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12925](https://school.programmers.co.kr/learn/courses/30/lessons/12925)

### 풀이

```java

class Solution {
    public int solution(String s) {
        int answer = 0;
        
        answer = Integer.parseInt(s);
        
        return answer;
    }
}
```

- 이렇게 푸는 방법도 있음 - 참고

```java
import java.util.function.*;

class Solution {
    public int solution(String s) {
        Function<String, Integer> parser = Integer::parseInt;
        return parser.apply(s);
    }
}
```
