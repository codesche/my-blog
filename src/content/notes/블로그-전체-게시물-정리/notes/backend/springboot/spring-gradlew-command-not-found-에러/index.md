---
title: "[Spring] gradlew: command not found 에러"
description: "gradle wrapper를 이용해 jar 파일을 생성하던 중 만난 에러입니다."
pubDate: '2025-01-24'
tags: ["SpringBoot"]
---
gradle wrapper를 이용해 jar 파일을 생성하던 중 만난 에러입니다.

인텔리제이 터미널에서 해당 명령어를 입력했을시

```bash
$ gradlew build
```

다음과 같은 에러 문구를 접함

```bash
bash: gradlew: command not found
```

구글링을 해봤을 때 **gradlew에 실행권한이 없어** 발생한 에러로 아래와 같은 명령으로 실행권한을 부여한 후

```
chmod +x gradlew
```

$ ./gradlew build 입력했을 시 **BUILD SUCCESSFUL 되는 것을 확인**

**+ $ ./gradlew build 와 $ gradlew build 둘 다 해보신 후 인텔리제이 재부팅하는 것을 추천**
