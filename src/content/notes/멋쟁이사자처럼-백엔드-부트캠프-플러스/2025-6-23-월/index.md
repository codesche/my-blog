---
title: "2025-6-23 (월)"
description: "Github 링크: https://github.com/codesche/2025-likelion-exercise"
pubDate: '2025-06-23'
tags: ["JPA", "Jenkins"]
---
Github 링크: https://github.com/codesche/2025-likelion-exercise

## Jenkins 심화 - profile 적용(분기 처리)

### 폴더 구조 변경

![](./image-01.png)

![](./image-02.png)

backendProject 하위폴더에도 Dockerfile과 nginx.conf를 추가해준다.

```docker
FROM nginx:latest

# 기존 설정 제거 (선택적)
RUN rm /etc/nginx/nginx.conf

# 커스텀 nginx.conf 복사
COPY nginx.conf /etc/nginx/nginx.conf
```

```
worker_processes 1;

events {
    worker_connections 1024;
}

http {
    upstream spring_backend {
        server backend1:8080;
        server backend2:8080;
        server backend3:8080;
    }

    server {
        listen 80;

        location / {
            proxy_pass http://spring_backend;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        }

        location /ws-chat {
            proxy_pass http://spring_backend;
            proxy_http_version 1.1;
            proxy_set_header Upgrade $http_upgrade;
            proxy_set_header Connection "Upgrade";
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        }

        location /ws-gpt {
            proxy_pass http://spring_backend;
            proxy_http_version 1.1;
            proxy_set_header Upgrade $http_upgrade;
            proxy_set_header Connection "Upgrade";
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        }
    }
}
```

- backendProject > docker-compose.backend.yml 생성

```yaml
services:

#  redis:
#    image: redis
#    container_name: redis
#    ports:
#      - "6379:6379"
#
#
#  database:
#    image: mysql:8
#    container_name: database
#    ports:
#      - "3307:3306"
#    environment:
#      MYSQL_DATABASE: backendDB
#      MYSQL_ROOT_PASSWORD: ${DB_PASS}
#    volumes:
#      - ./volumes/mysql-data:/var/lib/mysql #내가 지정한 경로
#    healthcheck:
#      test: ["CMD", "mysqladmin", "ping", "-h", "localhost", '-u', 'root', '-p$$MYSQL_ROOT_PASSWORD']
#      timeout: 20s
#      retries: 10

  backend1:  # 서비스 이름은 컨테이너간 통신하기 위한 이름
    build: .
    container_name: backend1
    environment:
      PROJECT_NAME: 백앤드 서버1
      DB_SERVER: ${DB_SERVER}
      DB_PORT: ${DB_PORT}
      DB_USER: ${DB_USER}
      DB_PASS: ${DB_PASS}
      REDIS_HOST: ${REDIS_HOST}
    networks:
      - prod_server
#    depends_on:
#      - database
#      - redis

  backend2:  # 서비스 이름은 컨테이너간 통신하기 위한 이름
    build: .
    container_name: backend2
    environment:
      PROJECT_NAME: 백앤드 서버2
      DB_SERVER: ${DB_SERVER}
      DB_PORT: ${DB_PORT}
      DB_USER: ${DB_USER}
      DB_PASS: ${DB_PASS}
      REDIS_HOST: ${REDIS_HOST}
    networks:
      - prod_server
#    depends_on:
#      - database
#      - redis

  backend3:  # 서비스 이름은 컨테이너간 통신하기 위한 이름
    build: .
    container_name: backend3
    environment:
      PROJECT_NAME: 백앤드 서버3
      DB_SERVER: ${DB_SERVER}
      DB_PORT: ${DB_PORT}
      DB_USER: ${DB_USER}
      DB_PASS: ${DB_PASS}
      REDIS_HOST: ${REDIS_HOST}
#    depends_on:
#      - database
#      - redis
    networks:
      - prod_server

  nginx:
    build: ./nginx/.
    container_name: nginx
    ports:
      - "80:80"
    # volumes:
    #   - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro
    depends_on:
      - backend1
      - backend2
      - backend3
    networks:
      - prod_server

networks:
  prod_server:
    external: true
```

- 파일 구조 변경으로 인한 각 파일들 내용 수정
    - Data 폴더 안에 docker-compose.data.yml 작성
    - .env 파일 추가\
        ```yaml
        services:
        
        # docker network  create prod_server     도커 네트워크 만들어야 함! (명령어 실행)
          redis:
            image: redis
            container_name: redis
            ports:
              - "6379:6379"
            networks:
              - prod_server
            restart: unless-stopped
        
          database:
            image: mysql:8
            container_name: database
            ports:
              - "3307:3306"
            environment:
              MYSQL_DATABASE: backendDB
              MYSQL_ROOT_PASSWORD: ${DB_PASS}
            volumes:
              - ./volumes/mysql-data:/var/lib/mysql     #내가 지정한 경로
            healthcheck:
              test: ["CMD", "mysqladmin", "ping", "-h", "localhost", '-u', 'root', '-p$$MYSQL_ROOT_PASSWORD']
              timeout: 20s
              retries: 10
            networks:
              - prod_server
            restart: unless-stopped
        
        networks:
          prod_server:
            external: true
        ```
        

- Jenkins Script 수정 (localhost:7070 파이프라인 쪽에 적용)

```bash
pipeline {
    agent any

    environment {
        PROJECT_DIR = '/var/jenkins_home/workspace/backend5_Test_local/backendProject'   // 백앤드 서버 프로젝트 폴더
        COMPOSE_FILE = 'docker-compose.backend.yml'
    }

    stages {
         stage('Cleanup Containers') {
            steps {
                dir("${PROJECT_DIR}") {
                    sh "docker-compose -f ${COMPOSE_FILE} down"
                }
             }
          }
          
        stage('Build') {
          steps {
            dir("${PROJECT_DIR}") {
              sh 'chmod +x gradlew'
              sh './gradlew clean build'
            }
          }
        }
          
        stage('Compose Up') {
          steps {
            dir("${PROJECT_DIR}") {
              sh "docker-compose -f ${COMPOSE_FILE} up -d --build"
            }
          }
        }

        stage('Restart Nginx') {
          steps {
            sh 'docker restart nginx || true'
          }
        }
      }
}
```

- test 관련 파일 설정 모두 해제

```
plugins {
    id 'java'
    id 'org.springframework.boot' version '3.5.0'
    id 'io.spring.dependency-management' version '1.1.7'
}

group = 'org.example'
version = '0.0.1-SNAPSHOT'

java {
    toolchain {
        languageVersion = JavaLanguageVersion.of(17)
    }
}

configurations {
    compileOnly {
        extendsFrom annotationProcessor
    }
}

repositories {
    mavenCentral()
}

dependencies {
    implementation 'org.springframework.boot:spring-boot-starter-web'
    compileOnly 'org.projectlombok:lombok'
    developmentOnly 'org.springframework.boot:spring-boot-devtools'
    annotationProcessor 'org.projectlombok:lombok'
    testImplementation 'org.springframework.boot:spring-boot-starter-test'
    testRuntimeOnly 'org.junit.platform:junit-platform-launcher'

    // 20250620 - H2 database 추가
//    testImplementation 'com.h2database:h2' (주석 처리)

	   ... 중략 ...

}

tasks.named('test') {
    useJUnitPlatform()
}

```

```bash
#spring.datasource.url=jdbc:h2:mem:testdb
#spring.datasource.driver-class-name=org.h2.Driver
#spring.datasource.username=sa
#spring.datasource.password=
#spring.jpa.hibernate.ddl-auto=create-drop
#spring.jpa.database-platform=org.hibernate.dialect.H2Dialect
```

```java
package org.example.backendproject;

import org.junit.jupiter.api.Test;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.context.ActiveProfiles;

//@ActiveProfiles("test")
@SpringBootTest
class BackendProjectApplicationTests {

    @Test
    void contextLoads() {
    }

}

```

```java
package org.example.backendproject.stompwebsocket.redis;

import lombok.RequiredArgsConstructor;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Profile;
import org.springframework.data.redis.connection.RedisConnectionFactory;
import org.springframework.data.redis.listener.PatternTopic;
import org.springframework.data.redis.listener.RedisMessageListenerContainer;
import org.springframework.data.redis.listener.adapter.MessageListenerAdapter;

//@Profile("!test")
@RequiredArgsConstructor
@Configuration
public class RedisConfig {

    private final RedisSubscriber redisSubscriber;

    @Bean
    public RedisMessageListenerContainer container(RedisConnectionFactory redisConnectionFactory) {
        RedisMessageListenerContainer container = new RedisMessageListenerContainer();
        container.setConnectionFactory(redisConnectionFactory);

        container.addMessageListener(new MessageListenerAdapter(redisSubscriber), new PatternTopic("room.*"));
        container.addMessageListener(new MessageListenerAdapter(redisSubscriber), new PatternTopic("private.*"));       // 귓속말

        return container;
    }

}
```

- profile 설정: [application.properties](http://application.properties) - dev, prod 분기
    - `application-properties`
    
    ```yaml
    spring.application.name=backendProject
    
    # Jenkins
    spring.profiles.active=prod
    
    # local
    #spring.profiles.active=dev
    ```
    
    - `application-dev.properties`
    
    ```yaml
    spring.application.name=backendProject
    
    # 로컬 개발용
    db.server=${DB_SERVER:localhost}
    db.port=${DB_PORT:3307}
    db.username=${DB_USER:root}
    db.password=${DB_PASS:1234}
    REDIS.HOST=${REDIS_HOST:localhost}
    
    spring.data.redis.host=${REDIS.HOST}
    spring.data.redis.port=6379
    
    spring.datasource.url=jdbc:mysql://${db.server}:${db.port}/backendDB?serverTimezone=Asia/Seoul&characterEncoding=UTF-8&rewriteBatchedStatements=true
    spring.datasource.username=${db.username}
    spring.datasource.password=${db.password}
    
    openai.api.key=<OPENAI_API_KEY>
    
    spring.jpa.database-platform=org.hibernate.dialect.MySQL8Dialect
    spring.jpa.hibernate.ddl-auto=update
    
    ```
    
    - `application-prod.properties`\
        ```yaml
        spring.application.name=backendProject
        
        # 환경 변수에 값이 있으면 환경변수의 값을 쓰고
        # 환경 변수에 값이 없으면 뒤에 있는 default 값을 씀
        
        # 젠킨스 배포용
        db.server=${DB_SERVER:database}
        db.port=${DB_PORT:3306}
        db.username=${DB_USER:root}
        db.password=${DB_PASS:1234}
        REDIS.HOST=${REDIS_HOST:redis}
        
        spring.data.redis.host=${REDIS.HOST}
        spring.data.redis.port=6379
        
        spring.datasource.url=jdbc:mysql://${db.server}:${db.port}/backendDB?serverTimezone=Asia/Seoul&characterEncoding=UTF-8&rewriteBatchedStatements=true
        spring.datasource.username=${db.username}
        spring.datasource.password=${db.password}
        
        openai.api.key=<OPENAI_API_KEY>
        
        spring.jpa.database-platform=org.hibernate.dialect.MySQL8Dialect
        spring.jpa.hibernate.ddl-auto=update
        
        ```
        

- Jenkins 실행
    - 참고로 Jenkins 실행하기 전에 redis와 mysql 컨테이너를 수동으로 실행 시켜줘야 함\
        ```bash
        docker-compose -f docker-compose.data.yml up -d
        ```
        

### 에러 확인

- 젠킨스 컨테이너 삭제 후 재실행하니 정상적으로 동작됨

```bash
BackendProjectApplicationTests > contextLoads() FAILED
    java.lang.IllegalStateException at DefaultCacheAwareContextLoaderDelegate.java:180
        Caused by: org.springframework.beans.factory.BeanCreationException at AbstractAutowireCapableBeanFactory.java:1826
            Caused by: jakarta.persistence.PersistenceException at AbstractEntityManagerFactoryBean.java:431
                Caused by: org.hibernate.exception.JDBCConnectionException at SQLStateConversionDelegate.java:100
                    Caused by: com.mysql.cj.jdbc.exceptions.CommunicationsException at SQLError.java:165
                        Caused by: com.mysql.cj.exceptions.CJCommunicationsException at null:-1
                            Caused by: java.net.UnknownHostException at null:-1
```

## JPA

### Spring Data JPA

**1. Spring에서 사용하는 데이터 접근 방식**

![](./image-03.png)

- JPA(Java Persistence API)
    - JPA는 ORM 기술을 사용한 인터페이스의 집합
    - JPA는 인터페이스만 있고 직접 동작하는 구현체는 없음
    - JPA의 대표적인 구현체(실제로 동작하는 코드)\
        ![](./image-04.png)
        
        - Hibernate
        - **구현체는 JPA의 인터페이스의 명령을 보고 SQL을 만들며 DB와 통신하는 역할을 수행**

- ORM (Object Relational Mapping)

애플리케이션의 객체와 관계형 데이터베이스의 테이블을 자동으로 연결해주는 기술

![](./image-05.png)

- ORM의 주요 기능
    - 객체와 테이블 매핑
        - 객체의 속성을 데이터베이스 테이블의 컬럼과 자동으로 매핑함
    - SQL 자동 생성
        - ORM은 객체 지향 코드만 작성하면 자동으로 SQL 쿼리를 생성하여 실행
    - 데이터베이스 연산
        - 객체 지향 방식으로 데이터베이스의 CRUD 연산을 수행할 수 있음
    - 개발 생산성 향상
        - ORM을 사용하면 데이터베이스 관련 코드를 줄이고 개발 생산성을 높일 수 있음
    - 유지보수 용이
        - ORM을 사용하면 데이터베이스 구조 변경이 쉽게 반영되고, 유지보수 작업이 용이해짐

- EntityManager ← DB와 상호작용
    - JPA의 인터페이스 중 가장 핵심 인터페이스

![](./image-06.png)

**2. Spring Data JPA**

Spring에서 JPA(Java Persistence API)를 더 쉽게, 더 생산적으로 사용할 수 있도록 Spring에서 만든 확장 라이브러리

**3. Spring Data JPA의 특징**

- 기본 CRUD 메서드 제공

![](./image-07.png)

- SQL 자동 생성

![](./image-08.png)

![](./image-09.png)

- Spring Data JPA에서 발생하는 일

![](./image-10.png)

- 3계층 구조
    - Controller → Service → Repository
        - Controller: 사용자의 요청 처리 및 응답 처리
        - Service: 비즈니스 로직 처리 (저장, 수정, 삭제, 조회)
        - Repository: Database 통신 담당

### 실습 진행 방식

- **회원 가입, 내 정보 수정, 게시판 글쓰기, 댓글 달기, 댓글에 댓글 달기**
- **로그인에 Security 적용**
- **소셜 로그인 적용 (OAuth2)**
- **로그 수집 대시보드**
- **서버 성능 모니터링 대시보드**

⇒ 6/23(월) 기준 회원 가입과 로그인까지 진행

### JPA 심화

- Spring Data JPA의 엔티티 연관 관계 매핑
    - 연관관계의 방향 (단방향, 양방향)
    - 연관관계의 종류 (1:1, N:1, 1:N, N:N)
    - 연관관계의 주인
    - Fetch 전략 (즉시 로딩, 지연 로딩)
- 쿼리 메서드 자동 생성
- Auditing(자동 등록자/수정자, 등록일, 수정일 관리)
- 직접 JPQL, 네이티브 쿼리 작성 (게시글 검색)
- 페이징, 정렬 지원 (게시글 검색 페이징)
- 대용량 데이터 처리 (배치 insert)

![](./image-11.png)

- 1:1 (OneToOne) 관계
    - 회원가입 (회원 ↔ 프로필)
    - 한명의 회원은 하나의 프로필(상세정보, 주소)을 가짐

![](./image-12.png)

- 1:N(OneToMany) 관계 - 단방향

![](./image-13.png)

Order 클래스에는 member 필드가 없음, Order에서 member를 알 수 없음

Order에서 member를 알 수 없음

**단방향에서 생기는 문제**

⇒ Order에서 member를 알 수가 없어서 객체 접근 불가능 (order.getMember() ← 불가능)

- 1:N(OneToMany, ManyToOne) 관계 - (양방향)

![](./image-14.png)

- CascadeType 종류

![](./image-15.png)

- Fetch 전략

![](./image-16.png)

- 쿼리 메서드 SQL 자동 생성
    - 메서드 이름만 잘 지으면 JPA가 JPQL 쿼리를 자동으로 생성

![](./image-17.png)

### ‘회원가입 + 로그인’ 실습

- application.properties

```bash
spring.application.name=backendProject

# Jenkins
#spring.profiles.active=prod

# local
spring.profiles.active=local
+
# dev
#spring.profiles.active=dev

```

- application-local.properties

```yaml
spring.application.name=backendProject

db.server=${DB_SERVER:localhost}
db.port=${DB_PORT:3307}
db.username=${DB_USER:root}
db.password=${DB_PASS:1234}
REDIS.HOST=${REDIS_HOST:localhost}

spring.data.redis.host=${REDIS.HOST}
spring.data.redis.port=6379

spring.datasource.url=jdbc:mysql://${db.server}:${db.port}/backendDB?serverTimezone=Asia/Seoul&characterEncoding=UTF-8&rewriteBatchedStatements=true
spring.datasource.username=${db.username}
spring.datasource.password=${db.password}

openai.api.key=<OPENAI_API_KEY>

spring.jpa.database-platform=org.hibernate.dialect.MySQL8Dialect
spring.jpa.hibernate.ddl-auto=update
```

- User

```java
package org.example.backendproject.user.entity;

import jakarta.persistence.CascadeType;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.FetchType;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.OneToOne;
import lombok.AllArgsConstructor;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;
import org.example.backendproject.Auth.entity.Auth;

@NoArgsConstructor
@AllArgsConstructor
@Getter
@Setter
@Entity
public class User {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, unique = true)
    private String userid;

    @Column(nullable = false)
    private String password;

    @OneToOne(mappedBy = "user", cascade = CascadeType.ALL, fetch = FetchType.LAZY)
    private UserProfile userProfile;

    @OneToOne(mappedBy = "user", cascade = CascadeType.ALL, fetch = FetchType.LAZY)
    private Auth auth;

}
```

- UserProfile

```java
package org.example.backendproject.user.entity;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.OneToOne;
import lombok.AllArgsConstructor;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

@AllArgsConstructor
@NoArgsConstructor
@Getter
@Setter
@Entity
public class UserProfile {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false)
    private String username;

    @Column(nullable = false, unique = true)
    private String email;

    @Column(nullable = false)
    private String phone;

    @Column(nullable = false)
    private String address;

    @OneToOne                       // 1:1 관계
    @JoinColumn(name = "user_id")
    private User user;

}

```

- UserRepository

```java
package org.example.backendproject.user.repository;

import java.util.Optional;
import org.example.backendproject.user.entity.User;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface UserRepository extends JpaRepository<User, Long> {

    Optional<User> findByUserid(String userid);

}
```

- UserDTO

```java
package org.example.backendproject.user.dto;

import lombok.AllArgsConstructor;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

@NoArgsConstructor
@AllArgsConstructor
@Getter
@Setter
public class UserDTO {

    private Long id;
    private String userid;

    private String username;
    private String email;
    private String phone;
    private String address;

}
```

- Auth

```java
package org.example.backendproject.Auth.entity;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.FetchType;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.OneToOne;
import lombok.AllArgsConstructor;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;
import org.example.backendproject.user.entity.User;

@NoArgsConstructor
@AllArgsConstructor
@Getter
@Setter
@Entity
public class Auth {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false)
    private String tokenType;

    @Column(nullable = false)
    private String accessToken;

    @Column(nullable = false)
    private String refreshToken;

    @OneToOne(fetch = FetchType.LAZY)           // 1:1 관계, 지연로딩 적용 -> Auth 엔티티 조회할 때 user 객체는 불러오지 않음
    @JoinColumn(name = "user_id")               // auth.getUser()에 실제로 접근할 때 User 쿼리 발생!!
    private User user;

}

```

- SignUpRequestDto

```java
package org.example.backendproject.Auth.dto;

import lombok.AllArgsConstructor;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
public class SignUpRequestDTO {

    private String userid;
    private String password;
    private String username;
    private String email;
    private String phone;
    private String address;

}

```

- LoginRequestDTO

```java
package org.example.backendproject.Auth.dto;

import lombok.AllArgsConstructor;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
public class LoginRequestDTO {

    private String userid;
    private String password;

}
```

- AuthRepository

```java
package org.example.backendproject.Auth.repository;

import org.example.backendproject.Auth.entity.Auth;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface AuthRepository extends JpaRepository<Auth, Long> {

}

```

- AuthService

```java
package org.example.backendproject.Auth.service;

import jakarta.transaction.Transactional;
import lombok.RequiredArgsConstructor;
import org.example.backendproject.Auth.dto.LoginRequestDTO;
import org.example.backendproject.Auth.dto.SignUpRequestDTO;
import org.example.backendproject.user.dto.UserDTO;
import org.example.backendproject.user.entity.User;
import org.example.backendproject.user.entity.UserProfile;
import org.example.backendproject.user.repository.UserRepository;
import org.springframework.stereotype.Service;

@RequiredArgsConstructor
@Service
public class AuthService {

    private final UserRepository userRepository;

    @Transactional                              // 해당 어노테이션 선언해야 저장이 된다.
    public void signUp(SignUpRequestDTO dto) {

        // 사용자 조회 여부 확인, null값 체크
        if (userRepository.findByUserid(dto.getUserid()).isPresent()) {
            throw new RuntimeException("사용자가 이미 존재합니다.");
        }

        User user = new User();
        user.setUserid(dto.getUserid());
        user.setPassword(dto.getPassword());

        UserProfile profile = new UserProfile();
        profile.setUsername(dto.getUsername());
        profile.setEmail(dto.getEmail());
        profile.setPhone(dto.getPhone());
        profile.setAddress(dto.getAddress());

        /**  연관관계 설정 **/
        profile.setUser(user);
        user.setUserProfile(profile);

        userRepository.save(user);
    }

    public UserDTO login(LoginRequestDTO loginRequestDTO) {
        User user = userRepository.findByUserid(loginRequestDTO.getUserid())
            .orElseThrow(() -> new RuntimeException("사용자를 찾을 수 없습니다."));

        if (!loginRequestDTO.getPassword().equals(user.getPassword())) {
            throw new RuntimeException("비밀번호를 찾을 수 없습니다.");
        }

        UserDTO userDTO = new UserDTO();
        userDTO.setId(user.getId());
        userDTO.setUserid(user.getUserid());

        userDTO.setUsername(user.getUserProfile().getUsername());
        userDTO.setEmail(user.getUserProfile().getEmail());
        userDTO.setPhone(user.getUserProfile().getPhone());
        userDTO.setAddress(user.getUserProfile().getAddress());

        return userDTO;
    }
}

```

- AuthController

```java
package org.example.backendproject.Auth.controller;

import com.fasterxml.jackson.databind.ObjectMapper;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.example.backendproject.Auth.dto.LoginRequestDTO;
import org.example.backendproject.Auth.dto.SignUpRequestDTO;
import org.example.backendproject.Auth.service.AuthService;
import org.example.backendproject.user.dto.UserDTO;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RequiredArgsConstructor
@RestController
@RequestMapping("/api/auth")
@Slf4j
public class AuthController {

    private final AuthService authService;

    /** 회원가입 **/
    @PostMapping("/signUp")
    public ResponseEntity<String> signUp(@RequestBody SignUpRequestDTO signUpRequestDTO) {
        try {
            authService.signUp(signUpRequestDTO);
            return ResponseEntity.ok("회원가입 성공");
        } catch (Exception e) {
            log.error(e.getMessage());
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body(e.getMessage());     // 401
        }
    }

    /** 로그인 **/
    @PostMapping("/login")
    public ResponseEntity<UserDTO> login(@RequestBody LoginRequestDTO loginRequestDTO) {
        try {
            UserDTO loginUser = authService.login(loginRequestDTO);
            log.info("로그인 성공 = " + new ObjectMapper().writeValueAsString(loginRequestDTO));
            return ResponseEntity.ok(loginUser);
        } catch (Exception e) {
            log.error(e.getMessage());
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).build();     // 401
        }
    }

}

```

- Postman 테스트

![](./image-18.png)

- [localhost:8080](http://localhost:8080) 접속

![](./image-19.png)

- 로그인 후 화면

![](./image-20.png)

- DB에서 회원가입된 user 확인

![](./image-21.png)

- 로그를 통한 로그인 성공 확인

![](./image-22.png)

## 오늘 푸시한 커밋 리스트

| 날짜 | 커밋 메시지 |
| --- | --- |
| 2025-06-23 | [젠킨스 폴더 구조 변경 후 docker-compose.data.yml 생성](https://github.com/codesche/2025-likelion-exercise/commit/48d7152145a7afa09e2e72fa1dd9bb77dbc34b2f) |
| 2025-06-23 | [젠킨스 폴더 구조 변경 후 docker-compose.cicd.yml 수정](https://github.com/codesche/2025-likelion-exercise/commit/cb4f1823547f5e174d1888e4d5309684ff9a1890) |
| 2025-06-23 | [Data > .env 파일 추가](https://github.com/codesche/2025-likelion-exercise/commit/3cc78bd4ae5c36520bfd773d97ae733ddbef818b) |
| 2025-06-23 | [backendProject > .env 파일 추가](https://github.com/codesche/2025-likelion-exercise/commit/32fa2610cdd3aba6827a091f3e4c0b7135fc786c) |
| 2025-06-23 | [update readme](https://github.com/codesche/2025-likelion-exercise/commit/c9f62072979a5307b05724171ab88b9126a89912) |
| 2025-06-23 | [젠킨스 폴더 구성 변경 이후 nginx 폴더에 Dockerfile 생성](https://github.com/codesche/2025-likelion-exercise/commit/0e89ed212520b707e5dd091d2dfce149b4191e82) |
| 2025-06-23 | [젠킨스 폴더 구성 변경 이후 nginx 폴더에 Dockerfile 생성](https://github.com/codesche/2025-likelion-exercise/commit/cf2cb32e69b6edf83ad6fa942f4937447ff360c5) |
| 2025-06-23 | [젠킨스 폴더 구성 변경 이후 docker-compose.backend.yml 파일 생성](https://github.com/codesche/2025-likelion-exercise/commit/86890df7463e09938916ba5afbd4e4292352107b) |
| 2025-06-23 | [getRoomId() -> getTo() 로 변경](https://github.com/codesche/2025-likelion-exercise/commit/d5b046cacaad3839fd7f0dd460918e874c98b3a0) |
| 2025-06-23 | [H2 DB 설정 해제](https://github.com/codesche/2025-likelion-exercise/commit/a9a9f99411494893eb7a70748edbcf13af6d1223) |
| 2025-06-23 | [JPA 실습 위한 index.html 파일 추가](https://github.com/codesche/2025-likelion-exercise/commit/9e2782ef973ffc80d9a8aaf8d65f36d95b8699d7) |
| 2025-06-23 | [젠킨스 파일 구조 변경 이후 Jenkinsfile 수정](https://github.com/codesche/2025-likelion-exercise/commit/9763cb0e9e91f540a914cdf1f67ebbcf964c297f) |
| 2025-06-23 | [젠킨스 파일 구조 변경 이후 nginx.conf 파일 backendProject > nginx 폴더에 위치](https://github.com/codesche/2025-likelion-exercise/commit/8adee19ddf8b23119ec979e805fde4edec0fed32) |
| 2025-06-23 | [LoginRequestDTO 생성](https://github.com/codesche/2025-likelion-exercise/commit/a5efc8d98b66c3d9b1edfbc7ab46a2a8b8b47f2e) |
| 2025-06-23 | [젠킨스 빌드 위해 프로파일 test 주석 처리](https://github.com/codesche/2025-likelion-exercise/commit/cb3adaaaf4982d753cf091fe9eaf42107b292272) |
| 2025-06-23 | [SignUpRequestDTO 생성](https://github.com/codesche/2025-likelion-exercise/commit/2a4bd620c6bdc4a354da8070997509ba03d50166) |
| 2025-06-23 | [UserRepository 생성](https://github.com/codesche/2025-likelion-exercise/commit/85d90826ff93e8b9d7fe95f3ca9d471779c417c4) |
| 2025-06-23 | [UserProfile 생성](https://github.com/codesche/2025-likelion-exercise/commit/c49138e2167206f1e08e9a2ab6918042d87ac675) |
| 2025-06-23 | [UserDTO 생성](https://github.com/codesche/2025-likelion-exercise/commit/926bc8897ced17247cf786c684b0db931cfbe245) |
| 2025-06-23 | [User 엔티티 생성](https://github.com/codesche/2025-likelion-exercise/commit/76365d1a03df3810a4944feb141c566a4f6f4cb2) |
| 2025-06-23 | [JPA 실습 위한 html 파일 추가 - stompchat2.html](https://github.com/codesche/2025-likelion-exercise/commit/8c2768d9e6c0a6178eea9f02b7abb8f9fcdfe4c2) |
| 2025-06-23 | [JPA 실습 위한 html 파일 추가 - signup.html](https://github.com/codesche/2025-likelion-exercise/commit/4d474297d3f99f50f274ad39261b49e11e75e898) |
| 2025-06-23 | [JPA 실습 위한 html 파일 추가 - myinfo.html](https://github.com/codesche/2025-likelion-exercise/commit/f36a09cafd6bc0aa2c06b25f31ffcfcd4a960aaf) |
| 2025-06-23 | [JPA 실습 위한 html 파일 추가 - main.html](https://github.com/codesche/2025-likelion-exercise/commit/d4b8ddcfbe30134845f916756682d61bc0148801) |
| 2025-06-23 | [JPA 실습 위한 html 파일 추가 - gpt.html](https://github.com/codesche/2025-likelion-exercise/commit/5d975694f86e4cf0416985b47481edb104415518) |
| 2025-06-23 | [JPA 실습 위한 html 파일 추가 - board.html](https://github.com/codesche/2025-likelion-exercise/commit/377bf5aa6c0ffbd5b08094f5a79f9c71004a6b9f) |
| 2025-06-23 | [어노테이션 주석 처리 - test profile 설정 해제](https://github.com/codesche/2025-likelion-exercise/commit/51cff82d179c76621104d3ec8a7ed25131ea96af) |
| 2025-06-23 | [Auth 서비스 생성](https://github.com/codesche/2025-likelion-exercise/commit/f1c72bc60ca4ece68211dd6c85eb7c9f249225b2) |
| 2025-06-23 | [Auth 리포지토리 생성](https://github.com/codesche/2025-likelion-exercise/commit/d8695d58aa2d42903ba4ddab951f96f136108cb4) |
| 2025-06-23 | [Auth 컨트롤러 생성](https://github.com/codesche/2025-likelion-exercise/commit/2cd94ba81e60a948df285901b8de3b05aaf6920f) |
| 2025-06-23 | [Auth 엔티티 생성](https://github.com/codesche/2025-likelion-exercise/commit/d563704d9beb0f0b298dc3e85f0bac9979026aa4) |
| 2025-06-23 | [JPA 실습 위한 설정 파일 변경 - test 구성 파일 주석 처리](https://github.com/codesche/2025-likelion-exercise/commit/5fb793abbafbab5a332641b254114b2bbbe41bc0) |
| 2025-06-23 | [JPA 실습 위한 설정 파일 변경 - local (분기 처리)](https://github.com/codesche/2025-likelion-exercise/commit/26fdf68eb693b46b3e9dd2eaf9bbd7dc8f245f3a) |
| 2025-06-23 | [젠킨스 실습 위한 설정 파일 변경 - prd (분기 처리)](https://github.com/codesche/2025-likelion-exercise/commit/c1c89624688903c3129722d7907e8ebe3eb77b90) |
| 2025-06-23 | [젠킨스 실습 위한 설정 파일 변경 - dev (분기 처리)](https://github.com/codesche/2025-likelion-exercise/commit/5faae2dd865ad953308580c0c0860efd84894949) |
| 2025-06-23 | [JPA 실습 위한 설정 파일 변경](https://github.com/codesche/2025-likelion-exercise/commit/78f1bcdadeaf777b615fa6a3b01bb4f768206834) |
