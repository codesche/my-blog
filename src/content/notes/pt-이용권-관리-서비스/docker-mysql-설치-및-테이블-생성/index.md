---
title: "Docker MySQL 설치 및 테이블 생성"
description: "Docker MySQL 설치 및 테이블 생성"
pubDate: '2025-01-24'
tags: []
---
### Dockerfile 생성

- script

```bash

version: '3.8'
services:
  mysql:
    container_name: mysql_local
    image: mysql:8.0.30
    volumes:
      - ./db/conf.d:/etc/mysql/conf.d
      - ./db/initdb.d:/docker-entrypoint-initdb.d
    ports:
      - "3307:3307"
    environment:
      - MYSQL_DATABASE=pass_local
      - MYSQL_USER=pass_local_user
      - MYSQL_PASSWORD=passlocal123
      - MYSQL_ROOT_PASSWORD=passlocal123
      - TZ=Asia/Seoul

```

- 결과

```bash
docker-compose up -d --force-recreate
WARN[0000] /Users/haminsung/Desktop/project/pass-batch/docker-compose.yml: `version` is obsolete 
[+] Running 12/1
 ✔ mysql Pulled                                                                                                                                                                                   12.1s 
[+] Running 2/2
 ✔ Network pass-batch_default  Created                                                                                                                                                             0.0s 
 ✔ Container mysql_local       Started   
```

### 테이블 구조

![](./image-01.png)
