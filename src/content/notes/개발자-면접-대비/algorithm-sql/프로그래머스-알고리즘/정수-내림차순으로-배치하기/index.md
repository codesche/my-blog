---
title: "정수 내림차순으로 배치하기"
description: "정수 내림차순으로 배치하기"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12933](https://school.programmers.co.kr/learn/courses/30/lessons/12933)

### 풀이

```java
import java.util.*;

class Solution {
    public long solution(long n) {
        long answer = 0;
        StringBuilder sb = new StringBuilder();
        
        String[] arr = String.valueOf(n).split("");
        
        Arrays.sort(arr, Collections.reverseOrder());
        
        for (String value : arr) {
            sb.append(value);
        }
        
        answer = Long.parseLong(sb.toString());
        
        return answer;
    }
}
```

```java
import java.util.Arrays;

class Solution {
    public long solution(long n) {
        char[] arr = String.valueOf(n).toCharArray();
        Arrays.sort(arr);           // 오름차순
        
        // 뒤집기
        StringBuilder sb = new StringBuilder(new String(arr)).reverse();
        
        return Long.parseLong(sb.toString());
    }
}
```

```java
import java.util.*;

class Solution {
    public long solution(long n) {
        return Long.parseLong(
            Arrays.stream(String.valueOf(n).split(""))      // 배열 생성
                .sorted(Comparator.reverseOrder())          // 역순 정렬
                .reduce("", (x, y) -> x + y)                // 결과 더하기
        );
    }
}
```

```java
// 성능 면에서 제일 좋음
class Solution {
    public long solution(long n) {
        int[] count = new int[10];      // 0~9까지 숫자의 개수 저장

        // 각 자릿수의 숫자 카운팅
        while (n > 0) {
            count[(int)(n % 10)]++;
            n /= 10;
        }

        // 큰 수부터 조합
        long answer = 0;
        for (int i = 9; i >= 0; i--) {
            while (count[i]-- > 0) {
                answer = answer * 10 + i;
            }
        }

        return answer;
    }
}
```
