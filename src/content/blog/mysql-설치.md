---
title: "mysql 설치"
description: "docker를 활용하여 mysql 설치"
pubDate: '2025-01-22'
tags: ["MySQL"]
---
**참고링크:**
[https://velog.io/@gks990401/DBeaver-Docker-Mysql-연결-삽질일기](https://velog.io/@gks990401/DBeaver-Docker-Mysql-%EC%97%B0%EA%B2%B0-%EC%82%BD%EC%A7%88%EC%9D%BC%EA%B8%B0)

- docker를 활용하여 mysql 설치

```java
docker run --platform linux/amd64 -p 3306:3306 --name mysql_container -e MYSQL_ROOT_PASSWORD=루트 유저 비밀번호 -e MYSQL_DATABASE=testdb -e MYSQL_USER=사용자아이디 -eMYSQL_PASSWORD=비밀번호 -d mysql
```

- 오류 발생

![Untitled](./assets/mysql-설치/image-01.png)

- 기존에 DB가 설치되어 있어서 container port를 3307로 변경

```java
docker run --platform linux/amd64 -p 3307:3306 --name mysql_container -e MYSQL_ROOT_PASSWORD=루트 유저 비밀번호 -e MYSQL_DATABASE=testdb -e MYSQL_USER=사용자아이디 -eMYSQL_PASSWORD=비밀번호 -d mysql
```

- DBeaver 에서 해당 에러 발생 시 다음과 같이 수정
(8.0부터는 allowPublicKeyRetrieval=True 라는 설정을 추가해주어야 한다)

![Untitled](./assets/mysql-설치/image-02.png)

![Untitled](./assets/mysql-설치/image-03.png)

- db 테이블 생성

```sql
# 테이블 생성
CREATE TABLE main.sample (
	id INT NOT NULL,
	name varchar(100) NULL
)
ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;
```

```sql
# data insert
INSERT INTO main.sample (id,name) VALUES
	 (1,'abcd'),
	 (2,'effffff');
```

- 도커 컨테이너 시작

```
# MySQL Docker 컨테이너 시작 
docker start {컨테이너 이름} 

# MySQL Docker 컨테이너 중지 
docker stop {컨테이너 이름} 

# MySQL Docker 컨테이너 재시작 
docker restart {컨테이너 이름}
```

- 도커 컨테이너 접속

```
docker exec -it {컨테이너 이름} bash
```

- root 계정으로 mysql 접속

```
# root 계정으로 mysql 접속 
bash-4.4# mysql -u root -p
```
