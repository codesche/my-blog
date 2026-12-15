---
title: "로또의 최고 순위와 최저 순위"
description: "Solution 1"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/77484](https://school.programmers.co.kr/learn/courses/30/lessons/77484)

### 풀이

- Solution 1

```java

class Solution {
    public int[] solution(int[] lottos, int[] win_nums) {
        int[] rank = {6, 6, 5, 4, 3, 2, 1};
        int[] answer = new int[2];

        for (int lotto : lottos) {
            // 0인 것들은 당첨 번호로 가정
            if (lotto == 0) {
                answer[0]++;
            }

            for (int winNum : win_nums) {
                // 일치하는 번호가 있는 경우 최고 순위, 최저 순위 모두 증가
                if (lotto == winNum) {
                    answer[0]++;
                    answer[1]++;
                    break;
                }
            }
        }

        answer[0] = rank[answer[0]];
        answer[1] = rank[answer[1]];

        return answer;
    }
}
```

- Solution 2 - Map 활용

```java
import java.util.Arrays;
import java.util.HashMap;
import java.util.Map;

// 프로그래머스, 로또의 최고 순위와 최저 순위 정리 - Map을 활용한 풀이
class Solution {
    public int[] solution(int[] lottos, int[] win_nums) {
        Map<Integer, Boolean> map = new HashMap<>();
        int zeroCount = 0;

        for (int lotto : lottos) {
            if (lotto == 0) {
                zeroCount++;
                continue;
            }
            map.put(lotto, true);        // value가 쓰이지 않는데 굳이 true로 설정할 이유가 있었나?
        }

        int sameCount = 0;
        for (int winNum : win_nums) {
            if (map.containsKey(winNum)) {
                sameCount++;
            }
        }

        int maxRank = 7 - (zeroCount + sameCount);
        int minRank = 7 - sameCount;

        if (maxRank > 6) maxRank = 6;
        if (minRank > 6) minRank = 6;

        return new int[]{maxRank, minRank};
    }

    public static void main(String[] args) {
        ProLotto T = new ProLotto();
        System.out.println(Arrays.toString(T.solution(new int[]{44, 1, 0, 0, 31, 25},
            new int[]{31, 10, 45, 1, 6, 19})));
    }

}

```

- Solution 3 - 이진탐색 활용

```java
import java.util.*;

// 프로그래머스, 로또의 최고 순위와 최저 순위 정리 - 이진탐색 풀이
class Solution {
    public int[] solution(int[] lottos, int[] win_nums) {
        int[] rank = {6, 6, 5, 4, 3, 2, 1};
        int sameCount = 0;
        int zeroCount = 0;

        Arrays.sort(win_nums);
        for (int lotto : lottos) {
            if (Arrays.binarySearch(win_nums, lotto) > -1) {
                sameCount++;
            } else if (lotto == 0) {        // 0인 경우는 당첨번호로 취급
                zeroCount++;
            }
        }

        return new int[] {rank[sameCount + zeroCount], rank[sameCount]};
    }
}

```

- Solution 4 - Math 함수 활용

```java
// 프로그래머스, 로또의 최고 순위와 최저 순위 정리 - Math 함수 활용
class Solution {
    public int[] solution(int[] lottos, int[] win_nums) {
        int zero = 0;
        int matched = 0;
        for (int lotto : lottos) {
            if (lotto == 0) {
                zero++;
            } else {
                for (int winNum : win_nums) {
                    if (lotto == winNum) {
                        matched++;
                        break;
                    }
                }
            }
        }

        // 최대, 최소값 명확하게 지정
        int min = matched;
        int max = zero + matched;

        int[] answer = {Math.min(7 - max, 6), Math.min(7 - min, 6)};

        return answer;
    }
}

```
