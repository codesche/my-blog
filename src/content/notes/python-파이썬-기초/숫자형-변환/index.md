---
title: "숫자형 변환"
description: "숫자형 변환"
tags: []
---
```python
# 데이터를 숫자(정수, 실수) 로 형변환

# 문자형 -> 숫자형
var = '100'
print(var)
print(type(var))

var = int(var)
print(var)
print(type(var))

## 불리언형 -> 숫자형

var = True
print(var)
print(type(var))

var = float(var)
print(var)
print(type(var))

## 형변환 덧셈
str1 = '10'
str2 = '20'

print(str1 + str2)

print(int(str1) + int(str2))

# float 형, int형 변환
print(float(str1) + float(str2))

str1 = '3.14'
str2 = '1592'

print(str1 + str2)

print(float(str1) + int(str2))
```
