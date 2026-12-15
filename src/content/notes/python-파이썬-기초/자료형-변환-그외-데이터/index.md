---
title: "자료형 변환(그외 데이터)"
description: "자료형 변환(그외 데이터)"
tags: []
---
```python

# 빈 문자 => 데이터 없음
var = ''
print(var)
print(type(var))        # data type => str

var = bool(var)
print(var)
print(type(var))

var = ' '
print(var)
print(type)

## 논리형은 공백 문자를 캐스팅하면 true가 나옴
var = bool(var)
print(var)
print(type(var))

var1 = 'True'
var2 = 'False'

print(var1)
print(var2)
print(type(var1))
print(type(var2))

var1 = bool(var1)
var2 = bool(var2)
print(var1 + var2)              ## 2
print(type(var1 + var2))        ## int형

print(var1)                     ## true
print(var2)                     ## true

```
