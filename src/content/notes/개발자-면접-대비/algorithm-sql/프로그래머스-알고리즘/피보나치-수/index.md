---
title: "피보나치 수"
description: "재귀 + 메모이제이션 (Top-down DP)"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12945](https://school.programmers.co.kr/learn/courses/30/lessons/12945)

### 풀이

```java
class Solution {
    public int solution(int n) {
        int[] answer = new int[n + 1];
        
        answer[0] = 0;
        answer[1] = 1;
        
        for (int i = 2; i <= n; i++) {
            answer[i] = (answer[i - 2] + answer[i - 1]) % 1234567;
        }
        
        return answer[n];
    }
}
```

### 다른 풀이

- 재귀 + 메모이제이션 (Top-down DP)

```java
class Solution {
		private int[] memo;
	    
	    public int solution(int n) {
	        memo = new int[n + 1];
	        return fib(n);
	    }
	    
	    private int fib(int n) {
	        if (n == 0) return 0;
	        if (n == 1) return 1;
	        
	        if (memo[n] != 0) return memo[n];
	        
	        return memo[n] = (fib(n - 1) + fib(n - 2)) % 1234567;
	    }
}
```

- Stream 사용

```java
class Solution {
		public int solution(int n) {
        int[] fib = new int[n + 1];     // 배열 선언, n + 1
        fib[1] = 1;

        IntStream.rangeClosed(2, n).forEach(
            i -> fib[i] = (fib[i - 1] + fib[i - 2]) % 1234567
        );
        
        return fib[n];
    }
}
```
