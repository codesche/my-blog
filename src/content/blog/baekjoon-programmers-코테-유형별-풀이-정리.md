---
title: "[BaekJoon, Programmers] - 코테 유형별 풀이 정리"
description: "백준 5430 AC | 문자열 비교/역순/정제 등 |"
pubDate: '2025-07-31'
tags: ["Algorithm"]
---

### 유형별 리스트

| 유형 | 추천 문제 (링크 포함) | 설명 |
| --- | --- | --- |
| 🔡 문자열 처리 | [백준 9251 LCS](https://www.acmicpc.net/problem/9251)
[백준 5430 AC](https://www.acmicpc.net/problem/5430) | 문자열 비교/역순/정제 등 |
| 📊 자료구조 활용 | [백준 2164 카드2](https://www.acmicpc.net/problem/2164)
[백준 1406 에디터](https://www.acmicpc.net/problem/1406) | Queue, Stack, LinkedList |
| 🧭 구현 & 시뮬레이션 | [백준 14891 톱니바퀴](https://www.acmicpc.net/problem/14891)
[백준 15686 치킨배달](https://www.acmicpc.net/problem/15686) | 2차원 배열, 로직 구현 중심 |
| 🔍 탐색 (DFS/BFS) | [백준 2178 미로 탐색](https://www.acmicpc.net/problem/2178)
[백준 2468 안전 영역](https://www.acmicpc.net/problem/2468) | BFS/DFS 로직 구현 능력 |
| 🧠 그리디 | [백준 13305 주유소](https://www.acmicpc.net/problem/13305)
[백준 11047 동전 0](https://www.acmicpc.net/problem/11047) | 실무에서도 자주 쓰이는 최적화 유형 |
| 🧮 정렬/이분탐색 | [백준 1920 수 찾기](https://www.acmicpc.net/problem/1920)
[백준 2805 나무 자르기](https://www.acmicpc.net/problem/2805) | 이분탐색 로직 구현 |
| ⏱ 시간 관리 | [백준 1931 회의실 배정](https://www.acmicpc.net/problem/1931)
[백준 1202 보석 도둑](https://www.acmicpc.net/problem/1202) | 예약 시간 충돌, 최적 선택 로직 |

### 실무과제 유사 문제 리스트

| 문제 유형 | 문제 | 설명 |
| --- | --- | --- |
| ✅ **예약 시간 충돌 체크** | [프로그래머스 - 호텔 방 배정](https://school.programmers.co.kr/learn/courses/30/lessons/64063) | Union-Find로 동적 배정 |
| ✅ **스케줄 겹침 판단** | [백준 1931 - 회의실 배정](https://www.acmicpc.net/problem/1931)[프로그래머스 - 방금그곡](https://school.programmers.co.kr/learn/courses/30/lessons/17683) | 정렬 + 조건문 |
| ✅ **실시간 API 요청 제한 로직** | [프로그래머스 - 다리를 지나는 트럭](https://school.programmers.co.kr/learn/courses/30/lessons/42583) | Queue를 활용한 시간별 흐름 처리 |
| ✅ **시스템 로깅/상태 기록** | [프로그래머스 - 주차 요금 계산](https://school.programmers.co.kr/learn/courses/30/lessons/92341) | 상태 기록 → 시간 차 계산 |
| ✅ **실시간 동시성 처리** | [백준 13414 - 수강신청](https://www.acmicpc.net/problem/13414) | HashMap + Queue |
| ✅ **정렬 & 시간 계산** | [백준 1700 - 멀티탭 스케줄링](https://www.acmicpc.net/problem/1700) | 최적화, Greedy 사고력 강화 |
| ✅ **API 응답 조작 / 필터링** | [프로그래머스 - 뉴스 클러스터링](https://school.programmers.co.kr/learn/courses/30/lessons/17677) | 문자열 필터/조합 로직 |

### 오답노트 템플릿

```yaml
📌 문제 제목: [문제 이름]  
🔗 문제 링크: [링크 복붙]

🗂 분류: 문자열 / 구현 / DFS / 그리디 / 정렬 등

📅 날짜: [작성일]

---

❌ **틀린 이유**
- [예: 시간 초과 발생 → 반복문 중복]
- [예: 자료형 범위 초과 → int → long 변환 필요]

---

🔄 **개선 포인트**
- [예: 배열 정렬 후 조건 필터 먼저 적용]
- [예: visited 배열 초기화 누락 방지]

---

🧠 **핵심 로직 요약**
- 어떤 방식으로 접근했는가?
- 왜 그 방식이 틀렸는가?
- 정답은 어떤 구조인가?

```text
1. 입력 정제 (예: split, replace 등)
2. 조건 순서대로 분기 처리
3. 리스트 정렬 후 탐색

```
