---
title: "[Python] 짤막하게 얻어가는 5가지 개념 정리"
description: "괄호만 활용하면 string과 number를 함께 활용하는 상황에서도 훨씬 편하게 작성이 가능함"
pubDate: '2025-01-22'
tags: ["Algorithm"]
---
1. f-string
    1. 괄호만 활용하면 string과 number를 함께 활용하는 상황에서도 훨씬 편하게 작성이 가능함

```python
// 예제
ans = 1

print("정답은" + ans + "입니다") 

print(f'정답은 {ans} 입니다') 
```

```python
pi = 3.141592
print(f'{pi:.2f})   # 3.14
```

1. Unpacking
    1. 리스트나 튜플에서 값을 받아올 때 사용
        
        ```python
        person = ['희주',  20, 175]
        
        name, age, height = person
        ```
        
    2. 만약 unpacking 사용을 하지 않는다면…
        
        ```python
        name = person[0]
        age = person[1]
        height = person[2]
        ```
        

1. 삼항 연산자 (ternary)
    
    ```python
    [true_value] if [condition] else [false_value] # 파이썬 지원
    ```
    

1. lambda - 연산이 많이 들어가는 함수 작성할 때 활용

```python
def add(x,y):
	 return x + y

add = lambda x, y : x + y // 위의 add 함수와 같음
```

1. pprint - 2차원 배열을 접할 때, 혹은 json 데이터 읽을 때 빠질 수 없는 built-in function

```python
import pprint

numbers = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
print(numbers) # [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
pprint(numbers)
# [1, 2, 3]
# [4, 5]
# [6, 7, 8, 9]
```
