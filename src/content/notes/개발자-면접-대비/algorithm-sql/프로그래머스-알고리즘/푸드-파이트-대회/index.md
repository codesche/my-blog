---
title: "푸드 파이트 대회"
description: "푸드 파이트 대회"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/134240](https://school.programmers.co.kr/learn/courses/30/lessons/134240)

### 풀이

```jsx
/**
1. 1:1 대결, 매 대결(음식의 종류와 양이 바뀜)
2. 일렬로 음식 배치
3. 왼쪽--------물---------오른쪽
4. 공정성: 음식의 종류와 양은 같아야 함 + 먹는 순서도 같아야 함
5. 칼로리가 낮은 음식을 먼저 먹도록 배치

==============================

<사례>
1. 3가지 음식 준비 됨
2. 1번 음식 3개, 2번 음식 4개, 3번 음식 6개 (물은 0번)
3. food 배열: [1, 3, 4, 6]
*/

class Solution {
    public String solution(int[] food) {
        StringBuilder sb = new StringBuilder();
        
        // 배열 길이만큼 돌린다 + 0번째 요소는 물이므로 고려 X
        // 배열 인덱스를 요소의 1/2만큼 반복시켜서 sb에 추가
        for (int i = 1; i < food.length; i++) {
            sb.append(String.valueOf(i).repeat(food[i] / 2));
        }
        
        return sb.toString() + "0" + sb.reverse().toString();
    }
}
```
