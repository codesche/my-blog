---
title: "N과 M(1)"
description: "결정 단계(Depth): 현재까지 채운 수의 개수 depth (0  M)"
tags: []
---
### 링크

[https://www.acmicpc.net/problem/15649](https://www.acmicpc.net/problem/15649)

### 핵심 아이디어

- 결정 단계(Depth): 현재까지 채운 수의 개수 `depth` (0 ~ M)
- 선택지(choices): 1부터 N까지의 수 중 아직 쓰지 않은 수
- 제약(Constraints): 같은 수를 두 번 쓰지 않기 → visited[i]로 관리
- 완성 조건(Goal): `depth == M` 이면 현재 순열을 출력
- 되돌리기(Backtrack): 자식 호출이 끝나면 상태(visited, 배열) 원복

뿌리에서 시작해 매 단계마다 사용하지 않은 수를 하나씩 붙여 내려가고, 길이가 M이 되면 출력하고 한 단계 올라가 **다른 선택지**로 갈아타는 구조.

### 의사코드

```java
dfs(depth):
	if depth == M:
		print(path)
		return
	for x in 1..N:
		if not used[x]:
			used[x] = true
			path[depth] = x
			dfs(depth + 1)
			used[x] = false      // 되돌리기
```

- 시간복잡도: 대략 **P(N, M) = N × (N-1) × ... × (N-M+1)**
- 공간복잡도: 재귀 깊이 O(M) + used 배열 O(N)

### 예시

- depth=0에서 선택지 {1,2,3,4}
- 1을 고르면 depth=1, 선택지 {2,3,4} → (1,2),(1,3),(1,4)
- 2를 고르면 depth=1, 선택지 {1,3,4} → (2,1),(2,3),(2,4)
- … 이런 식으로 전부 탐색

### 문제풀이

```java
package backtracking;

import java.io.*;
import java.util.*;

// 백준 - N과 M (1), 실버 3
// 1부터 N까지 자연수 중에서 중복 없이 M개를 고른 수열
// 입력: 3 1, 4 2
public class Baek15649 {

    static int N;
    static int M;
    static boolean[] used;
    static int[] path;
    static StringBuilder sb = new StringBuilder();

    static void dfs(int depth) {
        if (depth == M) {
            for (int i = 0; i < M; i++) {
                sb.append(path[i]).append(' ');
            }
            sb.append('\n');
            return;
        }
        for (int x = 1; x <= N; x++) {
            if (!used[x]) {
                used[x] = true;     // 선택
                path[depth] = x;
                dfs(depth + 1);
                used[x] = false;
            }
        }
    }

    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer st = new StringTokenizer(br.readLine());
        N = Integer.parseInt(st.nextToken());
        M = Integer.parseInt(st.nextToken());

        used = new boolean[N + 1];
        path = new int[M];

        dfs(0);
        System.out.print(sb.toString());
    }
}

```
