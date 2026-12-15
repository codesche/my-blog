---
title: "Database 실무 기초"
description: "WHERE는 조회하려는 데이터들의 조건을 거는 문법이다."
pubDate: '2026-01-05'
tags: ["Database"]
---

### WHERE 1=1이 뭐임?

WHERE는 조회하려는 데이터들의 조건을 거는 문법이다.

‘1=1’은 말그대로 참을 의미한다.

```sql
SELECT *
FROM CUSTOMERS
WHERE 참
AND CUSTOMER_ID = '3'
```

해석하면 CUSTOM_ID 가 ‘3’인 데이터들을 모두(참) 조회한다 라는 뜻이다.

### 왜 WHERE 1=1 절을 쓸까?

- 쿼리 디버깅 시, 주석처리가 편하다.

```sql
SELECT *
FROM CUSTOMERS
WHERE CUSTOMER_ID = '3'
AND COMPANY_NAME LIKE 'L%';
```

COMPANY_NAME LIKE 'L%' 인 데이터가 잘 조회되는지 확인하기 위해

CUSTOMER_ID = ‘3’인 조건행을 잠시 주석처리하고 싶다면

```sql
SELECT *
FROM CUSTOMERS
WHERE --CUSTOMER_ID = '3'
--AND COMPANY_NAME LIKE 'L%';
```

다음과 같이 처리할 수 있다. 하지만 이럴 경우 주석을 두 번이나 달아야 한다.

```sql
SELECT *
FROM CUSTOMERS
WHERE 1=1
-- AND CUSTOMER_ID = '3'
AND COMPANY_NAME LIKE 'L%';
```

WHERE 1=1 을 사용하면 비교적 쉽게 주석처리를 하면서 디버깅할 수 있다.

- 동적쿼리에서 특정상황마다 WHERE절을 다르게 작성해줘야 할 때 편리하다.

- **동적쿼리란?**
    
    동적쿼리는 조건에 따라서 결과값이 달라지는 쿼리를 의미한다.
    
    대표적으로, 파라미터를 받아서 조건을 거는 경우가 있다.
    
    ```sql
    DECLARE @CUSTEOMER_ID nchar(10)
    DECLARE @COMPANY_NAME nvarchar(80)
    
    SELECT *
    FROM CUSTOMERS
    WHERE CUSTOMER_ID = @CUSTOMER_ID
    AND COMPANY_NAME = @COMPANY_NAME
    ```
    
    위 쿼리는 @CUSTOMER, @COMPANY_NAME의 값에 따라서 SELECT하는 결과값이 달라진다.
    이렇게 SELECT되는 값이 고정되지 않고, 바꿀 수 있는 쿼리를 동적쿼리라고 한다.
    
    - 정적쿼리
    
    동적쿼리와는 반대로 결과값이 고정된 쿼리를 의미한다.
    
    ```sql
    SELECT * FROM CUSTOMER WHERE CUSTOMER_ID = '3'
    ```
    
    위 쿼리는 실행할 때마다 동일한 결과값을 낸다. 이런 쿼리를 정적 쿼리라고 한다.
    

우선, 특정상황마다 WHERE 절을 다르게 작성해야 할 때란 
흔히 조회조건이 있는 조회기능을 떠올리면 편하다.

예를 들어, 사용자가 CUSTOMER_ID를 조회조건으로 선택한 후 조회를 할 때는 CUSTOMER_ID로

COMPANY_NAME을 조회조건으로 선택한 경우 COMPANY_ID로

WHERE절의 조건을 걸어줘야 한다.

JAVA를 사용해서 소스를 만들어보면 아래와 같다.

```java
query1 = "SELECT * FROM CUSTOMER "

if(!cusotmerID.equals("") {
	query2 = "WHERE CUSTOMERID = '" + customerID + "'"
}
if(!companyName.equals("") {
	if(!customerId.equals("") {
    	query3 = "AND"
    } else {
    	query3 = "WHERE"
    }
	query4 = "COMPANAYNAME = '" + companayname + "'"
}
```

첫 조건에 WHERE가 붙어야하기 때문에 소스가 복잡해졌다.

지금은 조건이 2개밖에 없지만 3개, 4개로 늘어나면 더 복잡해질 것이다.

그래서 WHERE 1=1을 사용하면 단순한 소스로 수정할 수 있다.

```java
query1 = "SELECT * FROM CUSTOMER WHERE 1=1 "

if(!cusotmerID.equals("") {
	query2 = "AND CUSTOMERID = '" + customerID + "'"
}
if(!companyName.equals("") {
	query2 = "AND COMPANYNAME = '" + companyName + "'"
}
```
