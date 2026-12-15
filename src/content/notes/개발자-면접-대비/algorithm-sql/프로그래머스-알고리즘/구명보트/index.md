---
title: "구명보트"
description: "구명보트"
tags: []
---
### 링크

### 풀이

- 일반 풀이

```java
class Solution {
		public int solution(int[] people, int limit) {
        int answer = 0;
        int length = people.length;
        int idx = 0;

        // 몸무게가 가장 적은 사람이 앞에 배치됨 [50, 50, 70, 80]
        // [50, 70, 80]
        Arrays.sort(people);

        for (int i = length - 1; i >= idx; i--) {
            if (people[i] + people[idx] <= limit) {         // 무게 제한보다 같거나 작을 때
                answer++;
                idx++;
            } else {
                answer++;
            }
        }

        return answer;
    }
}
```

- 투 포인터 풀이

```java
class Solution {
		public int solution(int[] people, int limit) {
        Arrays.sort(people);            // 정렬

        int left = 0;
        int right = people.length - 1;
        int answer = 0;

        while (left <= right) {
            if (people[left] + people[right] <= limit) {
                left++;     // 가장 가벼운 사람 태우기
            }

            // 무조건 가장 무거운 사람 태우기
            right--;
            answer++;           // 보트 하나 사용
        }

        return answer;
    }
}
```

- 데크 활용한 풀이

```java
class Solution {
		public int solution(int[] people, int limit) {
        Arrays.sort(people);            // 정렬

        Deque<Integer> deque = new ArrayDeque<>();
        for (int p : people) {
            deque.push(p);
        }

        int answer = 0;                     // 보트 수
        while (!deque.isEmpty()) {
            if (deque.size() == 1) {        // 데크 사이즈가 1이면 루프 빠져나옴
                answer++;
                break;
            }
						
						// 데크의 앞과 끝의 요소로 무게 제한 조건 고려
            if (deque.peekFirst() + deque.peekLast() <= limit) {        
                deque.pollFirst();
            }

            deque.pollLast();           // 만약에 조건을 만족하지 않을 경우 한명만 태운다.
            answer++;
        }

        return answer;
    }
}
```
