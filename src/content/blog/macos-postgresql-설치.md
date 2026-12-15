---
title: "macOS PostgreSQL 설치"
description: "psql 접속 및 데이터베이스 생성"
pubDate: '2025-03-08'
tags: ["PostgreSQL"]
---

## PostgreSQL 설치하기

---

- 설치

```bash
$ brew install postgresql
```

- 서비스 시작

```bash
$ brew services start postgresql
```

- psql 접속 및 데이터베이스 생성

```bash
$ psql postgres
postgres=# CREATE DATABASE <databaseName>;
```

![](./assets/macos-postgresql-설치/image-01.png)

## 사용자 확인

---

```bash
postgres=# \du
```

![](./assets/macos-postgresql-설치/image-02.png)

## 사용자 생성

---

- postgres라는 유저명, password를 'postgres'로 설정하여 유저 생성
    - 세미콜론 입력하지 않으면 ‘CREATE ROLE’ 확인 안 됨!
    
    ![](./assets/macos-postgresql-설치/image-03.png)
    
    ```bash
    postgres=# CREATE ROLE postgres WITH LOGIN PASSWORD 'postgres';
    ```
    

## 사용자 권한 부여

---

```bash
postgres=# ALTER ROLE postgres CREATEDB;
postgres=# ALTER ROLE postgres CREATEROLE;
```

![](./assets/macos-postgresql-설치/image-04.png)

다시 유저를 확인해주면

```bash
postgres=# \du
```

![](./assets/macos-postgresql-설치/image-05.png)

## 새로 만든 유저로 접속하기

---

- postgres 유저로 접속

```bash
psql postgres -U postgres
```

![](./assets/macos-postgresql-설치/image-06.png)

cmd 창을 보면 `postgres =#` 에서 `postgres ⇒` 로 변한 것을 볼 수 있다.

`#` 은 superuser 이며 `>` superuser가 아니라는 뜻이다.

## 데이터베이스 생성

---

```bash
postgres=> CREATE DATABASE [데이터베이스명];
```

![](./assets/macos-postgresql-설치/image-07.png)

## 특정 유저에게 DB의 모든 권한 부여하기

---

```bash
postgres=> GRANT ALL PRIVIELEGES ON DATABASE [데이터베이스명] TO [유저명];
```

![](./assets/macos-postgresql-설치/image-08.png)

유저에게 DB 권한이 부여가 됨을 확인할 수 있다.

### 데이터베이스 리스트 보기

```bash
postgres=> \list
```

![](./assets/macos-postgresql-설치/image-09.png)

## 특정 데이터베이스로 연결하기

---

```bash
postgres=> \connect [데이터베이스명];
```

![](./assets/macos-postgresql-설치/image-10.png)

## DBeaver 연동

- 우클릭 → create → Connection 클릭

![](./assets/macos-postgresql-설치/image-11.png)

- PostgreSQL 아이콘 클릭

![](./assets/macos-postgresql-설치/image-12.png)

- 이전에 설정했던 username, password, Database를 입력해준다. 왼쪽 하단에 Test Connection 버튼을 클릭하여 잘 연동되는지 확인한다. Connected 라고 뜨면 연결 끝!

![](./assets/macos-postgresql-설치/image-13.png)

## 참고

---

[https://velog.io/@jochedda/Mac-OS-PostgreSQL-설치-및-접속-DBeaver-와-연결하기](https://velog.io/@jochedda/Mac-OS-PostgreSQL-%EC%84%A4%EC%B9%98-%EB%B0%8F-%EC%A0%91%EC%86%8D-DBeaver-%EC%99%80-%EC%97%B0%EA%B2%B0%ED%95%98%EA%B8%B0)

[https://medium.com/@parkopp/mac-유저를-위한-postgresql-설치-및-유저-데이터베이스-설정하기-67f5b6e6753d](https://medium.com/@parkopp/mac-%EC%9C%A0%EC%A0%80%EB%A5%BC-%EC%9C%84%ED%95%9C-postgresql-%EC%84%A4%EC%B9%98-%EB%B0%8F-%EC%9C%A0%EC%A0%80-%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%B2%A0%EC%9D%B4%EC%8A%A4-%EC%84%A4%EC%A0%95%ED%95%98%EA%B8%B0-67f5b6e6753d)

[https://rypro.tistory.com/221](https://rypro.tistory.com/221)
