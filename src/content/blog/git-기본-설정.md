---
title: "git 기본 설정"
description: "git 설정 및 내용 정리"
pubDate: '2025-01-22'
tags: ["Git"]
---
- git 설정 및 내용 정리
    - 최초 설정
        
        ```
        git config --global user.name "본인이름"
        git config --global user.email "본인 이메일 주소"
        
        # 확인
        git config --list
        ```
        
    
    - 저장소 만들기
        
        ```
        git init
        ```
        
    
    - 추가할 파일 더하기
        
        ```
        git add .
        ```
        
    
    - 상태 확인
        
        ```
        git status
        ```
        
    
    - 커밋
        
        ```
        git commit -m "메세지"
        ```
        
    
    - repository와 나의 로컬 프로젝트 연결
        
        ```
        git remote add origin https://github.com/minsung/test.git
        ```
        
    
    - 잘 연결되었는지 확인
        
        ```
        git remote -v
        ```
        
    
    - 깃허브에 업로드 (push)
        
        ```
        git push origin main
        ```
        
    - 커밋 되돌리기
        
        ```
        git reset --soft HEAD~1
        ```
