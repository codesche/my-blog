---
title: "기본 개념과 간단한 출력 명령"
description: "include <stdio.h>"
pubDate: '2025-04-07'
tags: ["C언어"]
---

### 학습내용

- #include <stdio.h>
    - include → 무언가를 가져온다.
    - <stdio.h> → c언어 내장 라이브러리
    - std(standard) - 표준
    - i(input) - 입력 - 표준입력 ⇒ ex) 키보드
    - o(output) - 출력 - 표준출력⇒ ex) 모니터

- 실습 코드

```c
//
//  main.c
//  myProject
//
//  Created by 하민성 on 4/7/25.
//

#include <stdio.h>

// int : 함수의 리턴 타입
// return 0 : 함수의 리턴 value

int main(void) {                                         // 메인함수 생성
    printf("C언어\n방학특강\n");                             // C언어는 큰따옴표로 감싸야만 문장으로 처리됨!!!
    printf("안녕하세요.\n");
    printf("저는 \"홍길동\" 입니다.\n");                      // 홍길동 인식
    
    // 숫자 출력
    printf("15\n");
    printf("번호 : %d\n나이 : %d\n", 15, 30);               // %d: decimal => 10진수 정수, 서식지정자
    return 0;
}

```

### 참고링크

[https://www.youtube.com/watch?v=kVxNBN49qbk&list=PLmAWMAo-opQwHLj_h1SCVwaaDcjrwR2R3](https://www.youtube.com/watch?v=kVxNBN49qbk&list=PLmAWMAo-opQwHLj_h1SCVwaaDcjrwR2R3)
