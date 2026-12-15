---
title: "Level1"
description: "JOIN 키: 두 테이블 모두 FLAVOR가 키이므로 ON F.FLAVOR = I.FLAVOR."
tags: []
---

### 1. 동물의 아이디와 이름

```sql
SELECT ANIMAL_ID, NAME FROM ANIMAL_INS ORDER BY ANIMAL_ID ASC;
```

### 2. 어린 동물 찾기

```sql
SELECT ANIMAL_ID, NAME FROM ANIMAL_INS WHERE INTAKE_CONDITION <> 'Aged';
```

### 3. 아픈 동물 찾기

```sql
-- 코드를 입력하세요
SELECT ANIMAL_ID, NAME FROM ANIMAL_INS WHERE INTAKE_CONDITION = 'Sick'; 
```

### 4. 이름이 없는 동물의 아이디

```sql
SELECT ANIMAL_ID FROM ANIMAL_INS WHERE NAME IS NULL;
```

### 5. 여러 기준으로 정렬하기

```sql
SELECT ANIMAL_ID, NAME, DATETIME
FROM ANIMAL_INS 
ORDER BY NAME ASC,
DATETIME DESC;
```

### 6. 과일로 만든 아이스크림 고르기

```sql
SELECT F.FLAVOR
FROM FIRST_HALF AS F
JOIN ICECREAM_INFO AS I
  ON I.FLAVOR = F.FLAVOR
WHERE F.TOTAL_ORDER > 3000
  AND I.INGREDIENT_TYPE = 'fruit_based'
ORDER BY F.TOTAL_ORDER DESC;
```

- **JOIN 키**: 두 테이블 모두 `FLAVOR`가 키이므로 `ON F.FLAVOR = I.FLAVOR`.
- **필터 먼저**: `WHERE`에서 주문량과 성분 조건으로 후보를 줄이고, 그다음 `ORDER BY`로 정렬.
- **출력 컬럼**: 문제 요구는 **맛 이름만**이므로 `F.FLAVOR`만 선택. (주문량은 정렬용)

```sql
SELECT F.FLAVOR
FROM FIRST_HALF F
WHERE F.TOTAL_ORDER > 3000
  AND EXISTS(
    SELECT 1
    FROM ICECREAM_INFO I
    WHERE I.FLAVOR = F.FLAVOR
      AND I.INGREDIENT_TYPE = 'fruit_based'
  )
ORDER BY F.TOTAL_ORDER DESC;
```

**인덱스**가 크면 도움:

- `ICECREAM_INFO (INGREDIENT_TYPE, FLAVOR)` 또는 `(FLAVOR)`
- `FIRST_HALF (TOTAL_ORDER, FLAVOR)` 혹은 `(FLAVOR, TOTAL_ORDER)`\
    실제 데이터 분포에 따라 선택.
    

---

### 코드 다시 보기

```sql
AND EXISTS (
    SELECT 1
    FROM ICECREAM_INFO I
    WHERE I.FLAVOR = F.FLAVOR
      AND I.INGREDIENT_TYPE = 'fruit_based'
)
```

### 해석 과정

1. 바깥 쿼리(`F`)에서 한 줄씩 가져온다.\
    → 즉, `FIRST_HALF`의 특정 맛(`F.FLAVOR`)을 잡고,
    
2. 서브쿼리 실행:\
    ```sql
    SELECT 1
    FROM ICECREAM_INFO I
    WHERE I.FLAVOR = F.FLAVOR
      AND I.INGREDIENT_TYPE = 'fruit_based'
    ```
    
    → `ICECREAM_INFO`에서 **같은 맛**이면서 **성분이 fruit_based**인 행을 찾는다.
    
3. 만약 그 조건을 만족하는 행이 **1개라도 있다면** `EXISTS(...)`는 `TRUE`.
    - 이 경우 바깥 쿼리의 `F` 행이 결과에 포함된다.
    - 없다면 `FALSE`, 즉 제외된다.

---

### `SELECT 1`은 왜 쓰는가?

- `EXISTS`는 실제로 반환된 값에 관심 없고, **행이 존재하는지만 확인**합니다.
- 그래서 `SELECT *` 대신 `SELECT 1`을 많이 씁니다. (관례 + 성능상 깔끔)

---

### JOIN vs EXISTS 비교

- **JOIN**: 두 테이블을 합쳐서 조건을 걸고 결과를 만든다.
- **EXISTS**: 바깥 테이블 기준으로 "조건 만족하는 상대 테이블의 행이 있냐?"만 본다.

두 방법 다 답은 같지만:

- `EXISTS`는 **존재 여부**만 확인 → 중복 걱정 없음.
- `JOIN`은 **조합된 행**을 만들기 때문에, 조인된 결과 중복을 신경 써야 할 때가 있음.

### 7. 흉부외과 또는 일반외과 의사 목록 출력하기

```sql
SELECT 
    D.DR_NAME, 
    D.DR_ID, 
    D.MCDP_CD, 
    DATE_FORMAT(D.HIRE_YMD, '%Y-%m-%d') AS HIRE_YMD
FROM DOCTOR AS D
WHERE D.MCDP_CD IN ('CS', 'GS')
ORDER BY D.HIRE_YMD DESC, D.DR_NAME ASC;
```

### 8. **12세 이하인 여자 환자 목록 출력하기**

```sql
SELECT 
    P.PT_NAME, 
    P.PT_NO, 
    P.GEND_CD, 
    P.AGE, 
    IFNULL(P.TLNO, 'NONE') AS TLNO
FROM PATIENT P
WHERE P.AGE <= 12
  AND P.GEND_CD = 'W'
ORDER BY P.AGE DESC, P.PT_NAME ASC;
```

### 9. 인기있는 아이스크림

```sql
SELECT
    F.FLAVOR
FROM FIRST_HALF F
ORDER BY F.TOTAL_ORDER DESC, F.SHIPMENT_ID ASC;
```

### 10. 재구매가 일어난 상품과 회원 리스트 구하기

```sql
SELECT
    OS.USER_ID,
    OS.PRODUCT_ID
FROM ONLINE_SALE OS
GROUP BY USER_ID, PRODUCT_ID
HAVING COUNT(*) >= 2
ORDER BY USER_ID ASC, PRODUCT_ID DESC;
```

- `WHERE` → 행 걸러내기
- `GROUP BY` → 묶기
- `HAVING` → 묶인 집합 걸러내기

### 11. 역순 정렬하기

```sql
SELECT
    A.NAME, A.DATETIME
FROM ANIMAL_INS A
ORDER BY ANIMAL_ID DESC;
```

### 12. 조건에 맞는 도서 리스트 출력하기

```sql
SELECT 
    B.BOOK_ID,
    DATE_FORMAT(B.PUBLISHED_DATE, "%Y-%m-%d") AS PUBLISHED_DATE
FROM BOOK B
WHERE B.CATEGORY = '인문'
    AND YEAR(PUBLISHED_DATE) = 2021
ORDER BY B.PUBLISHED_DATE ASC;
```

### 13. 평균 일일 대여요금 구하기

```sql
-- 코드를 입력하세요
SELECT ROUND(AVG(DAILY_FEE), 0) AS AVERAGE_FEE
FROM CAR_RENTAL_COMPANY_CAR
WHERE CAR_TYPE = 'SUV';
```

### 14. 강원도에 위치한 생산공장 목록 출력하기

```sql
-- 함수 적용이라 인덱스를 못 탈 수 있음.
SELECT 
    F.FACTORY_ID,
    F.FACTORY_NAME,
    F.ADDRESS
FROM FOOD_FACTORY F
WHERE LEFT(F.ADDRESS, 3) = '강원도'
ORDER BY FACTORY_ID;

-- LIKE로 해야 인덱스 적용이 가능
SELECT 
    F.FACTORY_ID,
    F.FACTORY_NAME,
    F.ADDRESS
FROM FOOD_FACTORY F
WHERE ADDRESS LIKE '강원도%'
ORDER BY FACTORY_ID;
```

### 15. 모든 레코드 조회

```sql
SELECT * FROM ANIMAL_INS ORDER BY ANIMAL_ID;
```

### 16. 상위 n개 레코드

```sql
SELECT NAME
FROM ANIMAL_INS
ORDER BY DATETIME ASC
LIMIT 1;

== 여러 명인 경우를 고려 ==
SELECT NAME
FROM ANIMAL_INS
WHERE DATETIME = (SELECT MIN(DATETIME) FROM ANIMAL_INS);
```

### 17. 조건에 맞는 회원수 구하기

```sql
SELECT COUNT(*) AS USERS
FROM USER_INFO
WHERE LEFT(JOINED, 4) = 2021
AND AGE BETWEEN 20 AND 29;

-- JOINED가 DATE 타입이라면 문자로 잘라 쓰는 대신 YEAR() 함수를 쓰는 게 더 직관적임
SELECT COUNT(*) AS USERS
FROM USER_INFO
WHERE YEAR(JOINED) = 2021
AND AGE BETWEEN 20 AND 29;
```

### 18. 파이썬 개발자 찾기

```sql
SELECT 
    D.ID, 
    D.EMAIL, 
    D.FIRST_NAME, 
    D.LAST_NAME
FROM DEVELOPER_INFOS D
WHERE SKILL_1 = 'Python'
OR SKILL_2 = 'Python'
OR SKILL_3 = 'Python'
ORDER BY D.ID;
```

### 19. 잔챙이 잡은 수 구하기

```sql
SELECT COUNT(*) AS FISH_COUNT
FROM FISH_INFO
WHERE LENGTH IS NULL;
```

### 20. 가장 큰 물고기 10마리 구하기

```sql
SELECT ID, LENGTH
FROM FISH_INFO
WHERE LENGTH IS NOT NULL
ORDER BY LENGTH DESC, ID ASC LIMIT 10;

-- 백틱 활용: 컬럼명이 함수와 같은 경우
SELECT ID, `LENGTH`
FROM FISH_INFO
WHERE `LENGTH` IS NOT NULL
ORDER BY `LENGTH` DESC, ID ASC
LIMIT 10;

-- 윈도우 함수 활용
SELECT ID, `LENGTH`
FROM (
    SELECT 
        ID, 
        `LENGTH`,
        ROW_NUMBER() OVER (ORDER BY `LENGTH` DESC, ID ASC) AS rn
    FROM FISH_INFO
    WHERE `LENGTH` IS NOT NULL
) AS sub
WHERE rn <= 10;
```

### 21. 이름이 있는 동물의 아이디

```sql
SELECT ANIMAL_ID 
FROM ANIMAL_INS 
WHERE NAME IS NOT NULL
ORDER BY ANIMAL_ID ASC;
```

### 22. 나이 정보가 없는 회원 수 구하기

```sql
SELECT COUNT(*) AS USERS
FROM USER_INFO
WHERE AGE IS NULL
```

### 23. 잡은 물고기의 평균 길이 구하기

```sql
SELECT ROUND(AVG(IFNULL(LENGTH, 10)), 2) AS AVERAGE_LENGTH 
FROM FISH_INFO;
```

### 24. 가장 비싼 상품 구하기

```sql
SELECT MAX(PRICE) AS MAX_PRICE FROM PRODUCT; 
```

### 25. 최댓값 구하기

```sql
SELECT MAX(DATETIME) AS 시간 FROM ANIMAL_INS;
```

### 26. 잡은 물고기 중 가장 큰 물고기의 길이 구하기

```sql
SELECT CONCAT(MAX(LENGTH), 'cm') AS MAX_LENGTH
FROM FISH_INFO;
```
