---
title: "엔티티 클래스 만들기"
description: "엔티티 클래스 / 엔티티 객체 의 두 가지 의미가 있음"
pubDate: '2025-01-24'
tags: []
---
- 엔티티 설계

```java
@Entity
@Table(name ="tbl_todo")
@Getter
@ToString
@Builder
@AllArgsConstructor
@NoArgsConstructor
public class Todo {
		@Id
		@GeneratedValue(strategy = GenerationType.IDENTITY)
		private Long tno;
		
		private String title;
		private String writer;
		private boolean complete;
		private LocalDate dueDate;
}
```

- 엔티티
    - 엔티티 클래스 / 엔티티 객체 의 두 가지 의미가 있음

- 두 가지 경우
    - 테이블 설계를 먼저 하는 경우
    - 테이블 설계를 하지 않고 자동으로 지정하는 경우
