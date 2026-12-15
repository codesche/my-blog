---
title: "14. Elements의 특징 및 렌더링하기"
description: "불변성 (React elements are immutable)"
pubDate: '2025-01-24'
tags: []
---
### Elements의 특징

![](./image-01.png)

- 불변성 (React elements are immutable)
    - 변하지 않는 성질
    - Elements 생성후에는 children이나 attributes를 바꿀 수 없다!

### Virtual DOM의 구성도

![](./image-02.png)

### Elements 렌더링하기

```jsx
const element = <h1>안녕, 리액트!</h1>
ReactDOM.render(element, document.getElementById('root'));
```

### 렌더링된 Elements를 업데이트하기

![](./image-03.png)

![](./image-04.png)
