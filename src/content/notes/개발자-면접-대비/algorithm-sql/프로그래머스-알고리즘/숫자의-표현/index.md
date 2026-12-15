---
title: "숫자의 표현"
description: "숫자의 표현"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12924](https://school.programmers.co.kr/learn/courses/30/lessons/12924)

### 풀이

```java
// 15를 표현하는 방법이 다음과 같다
// 1 + 2 + 3 + 4 + 5, 4 + 5 + 6, 7 + 8, 15

class Solution {
    public int solution(int n) {
        int answer = 0;         // 카운트 변수
        
        // 1부터 시작해서 모든 n까지 모든 경우의 수를 고려해본다 - 단순
        for (int i = 1; i <= n; i++) {
            int total = 0;      // 총합
            for (int j = i; j <= n; j++) {
                total += j;
                
                if (total == n) {
                    answer++;
                    break;
                } else if (total > n) {
                    break;
                }
            }
        }

        return answer;
    }
}
```
