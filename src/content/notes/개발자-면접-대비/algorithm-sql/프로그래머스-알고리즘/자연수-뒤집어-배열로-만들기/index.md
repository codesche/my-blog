---
title: "자연수 뒤집어 배열로 만들기"
description: "자연수 뒤집어 배열로 만들기"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/12932](https://school.programmers.co.kr/learn/courses/30/lessons/12932)

### 풀이

```java

import java.util.Arrays;

// 프로그래머스 - 자연수 뒤집어 배열로 만들기 (Lv1)
class Solution {
     public int[] solution(long n) {
         String str = String.valueOf(n);
         int length = str.length();
         int[] answer = new int[length];
         for (int i = 0; i < length; i++) {
             answer[i] = str.charAt(length - i - 1) - '0';
         }

         return answer;
     }
}

```
