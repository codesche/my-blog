---
title: "콜라츠 추측"
description: "콜라츠 추측"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12943](https://school.programmers.co.kr/learn/courses/30/lessons/12943)

### 코드

```java
// 자료형 범위 문제 때문에 n이 626331인 경우 이상한 값이 출력됨
class Solution {
    public int solution(long num) {
        int answer = 0;

        // 반복 시작
        while (num != 1) {
            if (answer == 500) return -1;
            
            if (num % 2 == 0) {
                num /= 2;
            } else {
                num = (num * 3) + 1;
            }

            answer++;
        }

        return answer;
    }
}
```
