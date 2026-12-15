---
title: "DB와 부트 프로젝트 생성"
description: "MySQL DB 연동 후 DB와 계정 생성"
pubDate: '2025-01-24'
tags: []
---
- MySQL DB 연동 후 DB와 계정 생성

```sql
CREATE DATABASE malldb;

CREATE USER 'malldbuser'@'localhost' IDENTIFIED BY 'Mall1234!';
CREATE USER 'malldbuser'@'%' IDENTIFIED BY 'Mall1234!';

GRANT ALL PRIVILEGES ON malldb.* TO 'malldbuser'@'localhost';
GRANT ALL PRIVILEGES ON malldb.* TO malldbuser@'%';
```
