---
title: "삼각형과 세 변"
description: "삼각형과 세 변"
tags: []
---
### 링크

[https://www.acmicpc.net/problem/5073](https://www.acmicpc.net/problem/5073)

### 풀이

```java
import java.io.*;
import java.util.*;

// 백준 - 삼각형과 세 변 (브론즈 3)
public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder sb = new StringBuilder();

        while (true) {
            StringTokenizer st = new StringTokenizer(br.readLine());
            int[] arr = new int[3];
            for (int i = 0; i < 3; i++) {
                arr[i] = Integer.parseInt(st.nextToken());
            }

            if (arr[0] == 0 && arr[1] == 0 && arr[2] == 0) {
                break;
            }

            Arrays.sort(arr);

            if (arr[0] + arr[1] <= arr[2]) {
                sb.append("Invalid");
            } else if (arr[0] == arr[1] && arr[1] == arr[2]) {
                sb.append("Equilateral");
            } else if (arr[0] == arr[1] || arr[1] == arr[2] || arr[0] == arr[2]) {
                sb.append("Isosceles");
            } else if (arr[0] != arr[1] && arr[1] != arr[2]) {
                sb.append("Scalene");
            }

            sb.append("\n");
        }

        System.out.println(sb);
    }
}

```
