---
title: "데이터 출력"
description: "데이터 출력"
tags: []
---
![Untitled](./image-01.png)

```python
userName = 'hong gil dong'
print(userName)

userAge = 20
print(userAge)

print('User name : ', userName, ' UserAge : ', userAge)     # 자동 개행

# end => 자동 개행 결정
print('3 * 5 = ', end='')     # 자동 개행 삭제
print(3 * 5)

# 포맷 문자열을 이용한 데이터 출력
print(f'User name : {userName}')
print(f'User age : {userAge}')
print(f'User name : {userName}, User age: {userAge}')

# \n : 개행, \t : 탭
print(f'User name :\t{userName}, \nUser age:\t{userAge}')
```
