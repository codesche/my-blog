---
title: "15. (실습) 시계 만들기"
description: "15. (실습) 시계 만들기"
pubDate: '2025-01-24'
tags: []
---
```jsx
import React from "react";

function Clock(props) {
    return (
        <div>
            <h1>안녕, 리액트!</h1>
            <h2>현재 시간: {new Date().toLocaleTimeString()}</h2>
        </div>
    )
}

export default Clock;
```

```jsx
const root = ReactDOM.createRoot(document.getElementById('root'));
	setInterval(() => {
		ReactDOM.render(
			<React.StrictMode>
			{/* <Library /> */}
				<Clock />
			</React.StrictMode>,
		 document.getElementById('root')
	);
}, 1000)
```
