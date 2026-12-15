---
title: "2024. 7. 1"
description: "유의미한 변화가 결과로 나온 것 또는 이를 구분하는 지점"
tags: []
---
### Git과 버전관리

![git.png](./image-01.png)

- 버전
    - 유의미한 변화가 결과로 나온 것 또는 이를 구분하는 지점
    - 패치: 시급한 오류 해결이나 비교적 규모가 작은 버전

- 버전 관리 시스템
    - 언제, 누가, 어떤 부분을 어떻게 변경했는지 확인 가능
    - 수정된 내용을 쉽게 공유
    - 특정 시점으로 돌아갈 수 있음
    - Git은 저장할 공간만 있다면 어디서나 사용 가능

- Macbook에서 branch 이름 보이게 하는 방법
    - [https://www.notion.so/Mac-branch-8e3b9e240cb0426c846a084560106b97](https://www.notion.so/Mac-branch-8e3b9e240cb0426c846a084560106b97)

- git 명령어 정리
    - [https://www.notion.so/git-0a90bd6bf79c41c5a0842e0627379fa4?pvs=4](https://www.notion.so/git-0a90bd6bf79c41c5a0842e0627379fa4?pvs=4)
- git 설정 및 내용 정리
    - 최초 설정\
        ```
        git config --global user.name "본인이름"
        git config --global user.email "본인 이메일 주소"
        
        # 확인
        git config --list
        ```
        
    
    - 저장소 만들기\
        ```
        git init
        ```
        
    
    - 추가할 파일 더하기\
        ```
        git add .
        ```
        
    
    - 상태 확인\
        ```
        git status
        ```
        
    
    - 커밋\
        ```
        git commit -m "메세지"
        ```
        
    
    - repository와 나의 로컬 프로젝트 연결\
        ```
        git remote add origin https://github.com/minsung/test.git
        ```
        
    
    - 잘 연결되었는지 확인\
        ```
        git remote -v
        ```
        
    
    - 깃허브에 업로드 (push)\
        ```
        git push origin main
        ```
        

- github 공유주소 링크
    - [https://han.gl/HauqZ](https://han.gl/HauqZ)

---

### Github 블로그 만들기 - 터미널에서 실행

- github 블로그 생성

```bash
~/Desktop/test $ git clone https://github.com/codesche/codesche.github.io.git
Cloning into 'codesche.github.io'...
remote: Enumerating objects: 3, done.
remote: Counting objects: 100% (3/3), done.
remote: Total 3 (delta 0), reused 0 (delta 0), pack-reused 0
Receiving objects: 100% (3/3), done.
~/Desktop/test $ ls
blog			company			testproject
codesche.github.io	home
~/Desktop/test $ cd codesche.github.io 
~/Desktop/test/codesche.github.io (main)$ ls
README.md
~/Desktop/test/codesche.github.io (main)$ rm -rf *
zsh: sure you want to delete the only file in /Users/haminsung/Desktop/test/codesche.github.io [yn]? y
~/Desktop/test/codesche.github.io (main)$ ls
~/Desktop/test/codesche.github.io (main)$ ls -al
total 0
drwxr-xr-x   3 haminsung  staff   96  7  1 15:49 .
drwxr-xr-x   8 haminsung  staff  256  7  1 15:49 ..
drwxr-xr-x  12 haminsung  staff  384  7  1 15:49 .git
~/Desktop/test/codesche.github.io (main)$ ls
~/Desktop/test/codesche.github.io (main)$ git add .
~/Desktop/test/codesche.github.io (main)$ git commit -m "first commit"
[main 1d9d422] first commit
 3 files changed, 95 insertions(+), 2 deletions(-)
 delete mode 100644 README.md
 create mode 100644 index.html
 create mode 100644 style.css
~/Desktop/test/codesche.github.io (main)$ git push
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 10 threads
Compressing objects: 100% (4/4), done.
Writing objects: 100% (4/4), 1.10 KiB | 1.10 MiB/s, done.
Total 4 (delta 0), reused 0 (delta 0), pack-reused 0
To https://github.com/codesche/codesche.github.io.git
   c7c3e08..1d9d422  main -> main
~/Desktop/test/codesche.github.io (main)$ 
```

- [github.io](http://github.io) 접속

```bash

npm install

npm start

# react 브랜치 생성
git switch -c react

# 브랜치 리스트 확인
git branch -l

# 파일 삭제
rm -rf *

# 에러나서 sudo로 변경 후 실행
npm i -g yarn

sudo npm i -g yarn

# React 폴더 생성
yarn create react-app .

yarn add gh-pages -D
```

- package.json\
    ```json
    "scripts": {
        "start": "react-scripts start",
        "build": "react-scripts build",
        "test": "react-scripts test",
        "eject": "react-scripts eject",
        "deploy": "gh-pages -d build"   // 추가
      },
    ```
    

- 홈페이지 추가\
    ```json
    "scripts": {
        "start": "react-scripts start",
        "build": "react-scripts build",
        "test": "react-scripts test",
        "eject": "react-scripts eject",
        "deploy": "gh-pages -d build"
      },
    
      "homepage": "https://codesche.github.io/",       // 추가, 띄어쓰기 하지 말것
    ```
    

- react 브랜치에 commit, push\
    ```bash
    git add .
    
    git commit -m 'react setting'
    
    git push -u origin react
    
    yarn build
    
    yarn deploy
    ```
    

- Github Pages > Deploy from a branch 로 설정 후 저장\
    ![Untitled](./image-02.png)
    

- 정리\
    ```bash
    - 리액트 소스 수정
    - git add .
    - git commit -m ‘메시지’
    - git push
    - yarn build
    - yarn deploy
    ```
    

- yarn local 에서 시작하는 방법\
    ```bash
    yarn start
    ```
    

---

## 기타

참고링크:
[https://velog.io/@kimheewon/GitHub-초기-세팅-및-업로드](https://velog.io/@kimheewon/GitHub-%EC%B4%88%EA%B8%B0-%EC%84%B8%ED%8C%85-%EB%B0%8F-%EC%97%85%EB%A1%9C%EB%93%9C)

git push origin master을 했는데 아래와 같은 에러가 뜨는 경우가 있다.

![](https://velog.velcdn.com/images/kimheewon/post/ff966441-18dd-404f-83a5-64d1828d9aca/image.png)

에러의 이유는 현재 브런치가 main인데 master branch에 푸시를 했기 때문이다.(로컬 환경에서 처음 git을 설정할때 main으로 생성되는 경우와 master로 생성되는 경우가 있다)

### ✅ 해결 방법

“git push origin main”으로 명령어를 재입력하거나, 혹은 master 브랜치에 올려야 할 경우 다음과 같은 순서로 명령어를 입력해 준다.

```
“앞부분 생략~”
```

```
”git branch -M master"
```

```
“git remote add origin https://github.com/heewonkimm/test.git”
```

```
“git push -u origin main”
```
