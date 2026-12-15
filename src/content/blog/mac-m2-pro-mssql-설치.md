---
title: "Mac M2 Pro MSSQL 설치"
description: "docker가 설치되었다는 것을 가정하고 진행한다. 설치 완료한 docker에 mssql을 올린다. 아래 명령어를 이용하여 MSSQL 2019 latest 버전을 설치한다. 먼저 이미지를 다운로드 받는다."
pubDate: '2025-03-07'
tags: ["MSSQL"]
---

### mssql docker 올리기

- docker가 설치되었다는 것을 가정하고 진행한다. 설치 완료한 docker에 mssql을 올린다. 아래 명령어를 이용하여 MSSQL 2019 latest 버전을 설치한다. 먼저 이미지를 다운로드 받는다.

```bash
docker pull mcr.microsoft.com/mssql/server:2019-latest
```

![](./assets/mac-m2-pro-mssql-설치/image-01.png)

- 이미지를 받은 이후에 설치를 진행한다.

```bash
$ docker run -e 'ACCEPT_EULA=Y' -e 'SA_PASSWORD=<your password>' -p 1433:1433 --name <mssql-server> -d mcr.microsoft.com/mssql/server:2019-latest
```

위에서 <your password> 부분에 꺽쇠까지 지우고, <mssql-server> 부분 역시 꺽쇠까지 지우고 DB server 이름을 지정해준다. 잘 설치가 되었으면 아래와 같이 나올 것이다.

WARNING 메세지는 일단 무시한다.

![](./assets/mac-m2-pro-mssql-설치/image-02.png)

- 프로세스를 확인한다. 아래처럼 나오면 실행이 된 것이다.

![](./assets/mac-m2-pro-mssql-설치/image-03.png)

- DBeaver 나 Datagrip 등의 DB툴을 활용하여 mssql 접속을 시도한다.
    - 이미지 받은 이후 설치 과정에서 입력한 username, password 를 입력한 후 “Test Connection” 을 입력하여 접속 성공하면 완료된다.

![](./assets/mac-m2-pro-mssql-설치/image-04.png)
