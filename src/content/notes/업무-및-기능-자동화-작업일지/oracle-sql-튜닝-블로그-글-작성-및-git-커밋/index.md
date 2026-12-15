---
title: "Oracle SQL 튜닝 블로그 글 작성 및 Git 커밋"
description: "유형: Database"
pubDate: '2026-04-11'
tags: []
---
유형: Database

## 작업 개요

2026년 4월 11일, Oracle SQL 튜닝 및 쿼리 작성 노하우를 담은 블로그 글을 작성하고 Git에 커밋했다. Frontend 데이터베이스에 `Oracle` 태그를 신규 추가하고, Git 저장소에 `database/oracle` 디렉토리를 생성했다.

---

## 작업 내역

### 1. Notion Frontend DB 태그 추가

- 기존 태그: HTML, CSS, JavaScript, TypeScript, React
- 신규 추가: `Oracle` (red)

### 2. Notion 글 발행

**포스트 제목**: Oracle SQL 튜닝, 이렇게 접근한다

**주요 내용**:

- 실행 계획(EXPLAIN PLAN) 확인 방법
- 인덱스 무력화 대표 패턴 (uc5d0 함수, 형변환, LIKE 와일드카드)
- 복합 인덱스 선두 컬럼 순서
- 조인 방식 선택 및 힌트 활용
- WITH절(CTE) 활용법
- 페이징 쿼리 (ROWNUM vs ROW_NUMBER)
- 통계 정보 관리 (DBMS_STATS)
- 실무용 분석 함수 (RANK, DENSE_RANK, 누적합계, 이동평균)

**태그**: Oracle

### 3. Git 파일 생성 및 커밋

| 경로 | 설명 |
| --- | --- |
| `database/oracle/oracle-sql-tuning-and-query-tips.md` | 블로그 포스트 전문 (Markdown) |

**커밋 메시지**: `feat: Oracle SQL 튜닝 및 쿼리 작성 노하우 포스트 추가`

**커밋 해시**: `31c5045`

---

## 저장소 디렉토리 구조

```
blog-repository/
├── database/          ← 신규 생성
│   └── oracle/
│       └── oracle-sql-tuning-and-query-tips.md
└── frontend/
    ├── Exercise/
    └── React/
```
