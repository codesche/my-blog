---
title: "docker 컨테이너 파일 이동 및 sql 파일 적용"
description: "MySQL 서비스 컨테이너 ID 값 확인 (해당 컨테이너 ID)"
pubDate: '2024-07-28'
tags: ["Docker"]
---
**참고:**
[https://losskatsu.github.io/it-infra/docker04/#12-컨테이너-실행](https://losskatsu.github.io/it-infra/docker04/#12-%EC%BB%A8%ED%85%8C%EC%9D%B4%EB%84%88-%EC%8B%A4%ED%96%89)

- MySQL 서비스 컨테이너 ID 값 확인 (해당 컨테이너 ID)

```bash
~ $ docker ps
CONTAINER ID   IMAGE     COMMAND                   CREATED      STATUS          PORTS                               NAMES
해당 컨테이너 ID   mysql     "docker-entrypoint.s…"   5 days ago   Up 14 minutes   33060/tcp, 0.0.0.0:
```

- 호스트 → 컨테이너 파일 전송
(호스트에 위치한 파일 경로 입력 후 docker 컨테이너명 입력 후 원하는 위치 디렉토리 지정)

```bash
(터미널1)# docker cp /home/dlinfo/work/text123.txt 225051b687b3:/home xxx.txt
```

- 다음 명령을 실행하여 MySQL 서비스 컨테이너 접속

```bash
docker exec -it eb8c7a2509c7 bash
```

- init-db 디렉토리 이동 (없다면 생성해주기)

```bash
mkdir init-db (없는 경우)
cd init-db
```

- mysql -u root -p 명령 실행하여 db 접속 후 테이블 및 데이터 잘 적용되는지 확인
    - 해당 명령은 반드시 sql 파일이 위치한 경로에서 실행해주어야 함!

```bash
mysql -u root -p 데이터베이스명 < ./[파일 이름].sql # SQL 스크립트 실행
```
