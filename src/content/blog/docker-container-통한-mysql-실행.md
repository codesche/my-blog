---
title: "docker container 통한 mysql 실행"
description: "docker container 통한 mysql 실행"
pubDate: '2024-08-05'
tags: ["Docker"]
---
## docker mysql setting

```bash
docker run --platform linux/amd64 -p 3306:3306 --name mysql_container -e MYSQL_ROOT_PASSWORD=<REDACTED> -e MYSQL_DATABASE=main -e MYSQL_USER=milky -e MYSQL_PASSWORD=<REDACTED> -d mysql
```

```bash
👤 docker run [--platform linux/amd64]
-p 3306:3306 (컨테이너포트:호스트포트)
--name {컨테이너 이름}
-e MYSQL_ROOT_PASSWORD={루트 유저 비밀번호}
-e MYSQL_DATABASE={데이터베이스 이름}
-e MYSQL_USER={유저 이름}
-e MYSQL_PASSWORD={비밀번호}
-d mysql
```

```bash
docker run --platform linux/amd64 -p 3307:3306 --name mysql_container -e MYSQL_ROOT_PASSWORD=<REDACTED> -e MYSQL_DATABASE=testdb -e MYSQL_USER=codesche -eMYSQL_PASSWORD=<REDACTED> -d mysql
```

# root 유저로 접근

```bash
$ docker exec -it <container-name> mysql -uroot -p
```

## 테이블 생성

```sql
CREATE TABLE testdb.sample (
id INT NOT NULL,
name varchar(100) NULL
)
ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;
```

# data insert

```sql
INSERT INTO main.sample (id,name) VALUES
(1,'abcd'),
(2,'effffff');
```
