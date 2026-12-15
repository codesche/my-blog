---
title: "K번째 수"
description: "Arrays.copyOfRange 활용"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/42748](https://school.programmers.co.kr/learn/courses/30/lessons/42748)

### 풀이

```java
import java.util.*;

class Solution {
    public int[] solution(int[] array, int[][] commands) {
        int length = commands.length;
        int[] answer = new int[length];
        int ansIdx = 0;
        
        for (int[] command : commands) {
            int start = command[0] - 1;
            int end = command[1] - 1;
            
            int[] data = new int[end - start + 1];
            int idx = 0;        // 인덱스 초기화
            for (int i = start; i <= end; i++) {
                data[idx++] = array[i];     
            }
            
            Arrays.sort(data);  // 배열 정렬
            
            answer[ansIdx++] = data[command[2] - 1];
        }
        
        return answer;
    }
}
```

### 다른 풀이

- Arrays.copyOfRange 활용

```java

import java.util.Arrays;

class Solution {
    public int[] solution(int[] array, int[][] commands) {
        int[] answer = new int[commands.length];

        for(int i = 0; i < commands.length; i++){
            int[] temp = Arrays.copyOfRange(array, commands[i][0]-1, commands[i][1]);
            
            Arrays.sort(temp);
            
            answer[i] = temp[commands[i][2] - 1];
        }

        return answer;
    }
}
```
