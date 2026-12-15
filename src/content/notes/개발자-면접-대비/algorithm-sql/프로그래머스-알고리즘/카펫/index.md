---
title: "카펫"
description: "카펫"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/42842](https://school.programmers.co.kr/learn/courses/30/lessons/42842)

### 풀이

```java
class Solution {
		 public int[] solution(int brown, int yellow) {
        int[] answer = new int[2];
        int total = brown + yellow;

        for (int i = 3; i <= total; i++) {
            int col = i;
            int row = total / col;

            if (row < 3) {
                continue;
            }

            if (row >= col) {
                if ((row - 2) * (col - 2) == yellow) {
                    answer[0] = row;
                    answer[1] = col;
                    break;
                }
            }
        }

        return answer;
    }
}
```

### 다른 풀이 - 수학적 유도

```java
/**
 * 전체 면적 = brown + yellow = width × height
 * 갈색 수식: brown = width * 2 + height * 2 - 4 (테두리니까)
 * 노란색 수식: yellow = (width - 2) * (height - 2)
 */

class Solution {
		public int[] solution(int brown, int yellow) {
        int total = brown + yellow;

        // 수학적 유도 기반 직접 계산
        for (int height = 3; height <= total / height; height++) {
            if (total % height == 0) {
                int width = total / height;

                if ((width - 2) * (height - 2) == yellow) {
                    return new int[]{width, height};
                }
            }
        }

        return null;
    }
}
```
