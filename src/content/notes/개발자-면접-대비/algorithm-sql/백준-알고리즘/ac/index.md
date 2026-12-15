---
title: "AC"
description: "명령어: 문자열로 주어지는 연산 명령 R(Reverse), D(Drop)"
tags: []
---

## 링크

---

[https://www.acmicpc.net/problem/5430](https://www.acmicpc.net/problem/5430)

## 문제 요약

---

- **명령어**: 문자열로 주어지는 연산 명령 `R`(Reverse), `D`(Drop)
- **동작**:
    - `R`: 배열의 순서를 뒤집음 (실제로 뒤집지 않고 논리적으로 처리 가능)
    - `D`: 배열의 첫 번째 수를 버림 (비어있으면 `error` 출력)
- **배열**: 문자열로 주어진 배열을 파싱하여 정수형 리스트로 저장해야 함.
- **여러 테스트 케이스 처리** 필요.
- 배열이 매우 클 수 있기 때문에 **입출력 최적화와 효율적인 구현**이 중요.

## 풀이 흐름 요약

---

### 입력 처리

```java
int t = Integer.parseInt(br.readLine()); // 테스트케이스 개수
while (t-- > 0) {
    String command = br.readLine();      // RDD 같은 명령어
    int n = Integer.parseInt(br.readLine());
    StringTokenizer st = new StringTokenizer(br.readLine(), "[],");
}
```

### 문자열 배열 파싱

- `[1,2,3,4]` 같은 문자열에서 대괄호와 쉼표를 제거하고 정수들만 추출해야 함.
- `StringTokenizer` 또는 `split`과 정규식을 활용할 수 있는데, `StringTokenizer`를 사용한 방식은 매우 안전함.

### 연산 처리 (핵심)

- `ArrayDeque`을 사용하여 <u>앞, 뒤 삭제 연산을 모두 O(1)</u>로 처리.
- `R`은 실제로 배열을 뒤집지 않고, `isRight`라는 **논리 플래그**로 방향만 관리.
- `D`는 `pollFirst()` 또는 `pollLast()`를 방향에 따라 호출하며, null이면 `error` 반환.

### 결과 출력

- `StringBuilder`로 출력 문자열을 구성하여 시간 초과를 방지.
- `deque`의 방향을 고려하여 하나씩 원소를 출력.

## 코드 관련 내용

---

### **1. Deque의 활용**

- 양쪽에서 삽입/삭제가 필요한 문제에서는 `ArrayDeque`를 쓰는 것이 가장 효율적이다.
- `LinkedList`보다 `ArrayDeque`가 성능이 더 좋다.

### **2. Reverse 연산 최적화**

- `R` 연산을 만날 때마다 실제로 배열을 뒤집지 않고, **isRight 불리언 변수**를 반전시키는 방식이 훨씬 더 효율적이다.
- 시간 복잡도를 줄일 수 있으며, 테스트 케이스가 수천 개일 때도 문제없이 작동한다.

### 3. 예외 처리 (`D` 연산 시 비어있을 경우)

- `pollFirst()`나 `pollLast()`가 null을 반환할 경우 `error`를 출력.
- 이 처리를 함수 내부에서 일관되게 잘 해주고 있음.

## 흐름도

---

```java
┌────────────────────────────┐
│       테스트케이스 입력      │
└────────────┬─────────────┘
             ▼
     ┌─────────────────┐
     │   명령어(command)  │  ← 예: "RDD"
     └─────────────────┘
             ▼
     ┌─────────────────┐
     │   배열 길이(n)     │  ← 예: 4
     └─────────────────┘
             ▼
     ┌──────────────────────┐
     │   배열 내용 파싱       │  ← 예: [1,2,3,4]
     └──────────────────────┘
             ▼
     ┌──────────────────────┐
     │    deque에 저장       │  ← ArrayDeque<Integer>
     └──────────────────────┘
             ▼
     ┌──────────────────────┐
     │  명령어 하나씩 처리     │
     │  → R이면 isRight 뒤집기 │
     │  → D면 앞/뒤에서 제거  │
     └──────────────────────┘
             ▼
     ┌──────────────────────┐
     │   에러 발생 시 종료     │ ← 비어있을 때 D 사용 시
     └──────────────────────┘
             ▼
     ┌──────────────────────┐
     │ 남은 deque 출력 구성  │ ← 방향에 따라 앞/뒤 출력
     └──────────────────────┘
             ▼
     ┌──────────────────────┐
     │  StringBuilder에 추가 │
     └──────────────────────┘
             ▼
     ┌──────────────────────┐
     │      최종 출력         │
     └──────────────────────┘

```

## 전체 풀이

---

```java
package algo250802;

import java.io.*;
import java.util.*;

/**
 * AC: 정수 배열에 연산을 하기 위해 만든 언어
 * R: 뒤집기, D: 버리기
 * R: 배열에 있는 수의 순서를 뒤집는 함수 (역순)
 * D: 첫 번째 수를 버리는 함수
 * -------------------------------------------
 * 배열이 비어있는데 D를 사용한 경우엔 에러가 발생
 * 함수는 조합하여 한 번에 사용할 수 있음
 * ex) RDD: 배열을 뒤집은 다음 처음 두 수를 버리는 함수
 */

// 백준 - AC (골드 5)
public class Baek5430 {

    public static BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
    public static StringBuilder sb = new StringBuilder();

    public static void main(String[] args) throws IOException {

        ArrayDeque<Integer> deque;
        StringTokenizer st;

        // 테스트 케이스 입력
        int t = Integer.parseInt(br.readLine());

        while (t-- > 0) {
            String command = br.readLine();     // p에 해당하는 명령어

            // 배열 길이 입력
            int n = Integer.parseInt(br.readLine());

            /*
             *  [a,b,c,...,x] 중 구분해야 할 것은 대괄호([, ])와 반점(,) 이다.
             *  StringTokenizer로 여러 구분자를 사용 하고 싶다면
             *  구분할 문자들을 합쳐서 넘겨주면 된다.
             *
             *  만약 split()을 사용하고싶은 경우 정규식으로는
             *  String input = br.readLine();
             *  String[] s = input.subString(1, input.length - 1).split(","); 을 해주어야 한다.
             *
             *  subString을 쓰지않고, split("[^0-9]") 또는,
             *  split("[\\[\\]\\,") 같이 정규식으로만 쓴다면 첫 번째 인자가 정규식에 걸려
             *  빈 문자열을 반환하게 되기 때문
             *
             *  ex)
             *  str = "[1,2,3,4]";
             *  strr[] = str.split("[\\[\\]\\,");
             *
             *  result)
             *  strr[0] = ""
             *  strr[1] = "1"
             *  strr[2] = "2"
             *  strr[3] = "3"
             *  strr[4] = "4"
             */

            st = new StringTokenizer(br.readLine(), "[],");

            deque = new ArrayDeque<>();

            // 덱에 배열 원소를 넣어줌
            for (int i = 0; i < n; i++) {
                deque.add(Integer.parseInt(st.nextToken()));
            }

            AC(command, deque);
        }

        System.out.println(sb);
    }

    public static void AC(String command, ArrayDeque<Integer> deque) {

        boolean isRight = true;

        for (char cmd : command.toCharArray()) {

            if (cmd == 'R') {
                isRight = !isRight;     // 방향 바꿔주기
                continue;
            }

            // 아래는 D의 경우

            // D 함수이면서 isRight가 true 일 경우
            if (isRight) {
                // 만약 반환된 원소가 없을 경우 error를 출력하도록 하고 함수 종료
                if (deque.pollFirst() == null) {
                    sb.append("error\n");
                    return;
                }
            } else {
                // 만약 반환된 원소가 없을 경우 error를 출력하도록 하고 함수 종료
                if (deque.pollLast() == null) {
                    sb.append("error\n");
                    return;
                }
            }
        }

        // 모든 함수들이 정상적으로 작동했다면 덱의 남은 요소들을 출력문으로 만들어줌
        makePrintString(deque, isRight);
    }

    public static void makePrintString(ArrayDeque<Integer> deque, boolean isRight) {

        sb.append('[');             // 여는 대괄호 먼저 StringBuilder에 저장

        if (!deque.isEmpty()) {     // 만약 출력할 원소가 한 개 이상일 경우
            if (isRight) {          // 정방향일경우
                sb.append(deque.pollFirst());       // 먼저 첫 번째 원소를 넘겨줌

                // 그 다음 원소부터 반점을 먼저 넘겨준 후 덱의 원소를 하나씩 뽑아 넘김
                while (!deque.isEmpty()) {
                    sb.append(',').append(deque.pollFirst());
                }
            } else {                // 역방향일경우
                sb.append(deque.pollLast());        // 먼저 뒤에서부터 첫 번째 원소를 넘겨줌

                // 그 다음 원소부터 반점을 먼저 넘겨준 후 덱의 원소를 뒤에서부터 하나씩 뽑아 넘김
                while (!deque.isEmpty()) {
                    sb.append(',').append(deque.pollLast());
                }
            }
        }

        sb.append(']').append('\n');
    }
}

```
