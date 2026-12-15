---
title: "숫자 문자열과 영단어"
description: "숫자 문자열과 영단어"
tags: []
---
### 링크

[https://school.programmers.co.kr/learn/courses/30/lessons/81301](https://school.programmers.co.kr/learn/courses/30/lessons/81301)

### 풀이

```jsx
class Solution {
    
    private static String[] words = {
        "zero", "one", "two",
        "three", "four", "five",
        "six", "seven", "eight",
        "nine"
    };
    
    public int solution(String s) {
        int answer = 0;
        
        /** replace를 쓰면 굳이 string의 문자를 고민하지 않고도
            한 방에 해결 가능 (대체 문자 변경 로직 활용)
        **/
        for (int i = 0; i < words.length; i++) {
            s = s.replace(words[i], String.valueOf(i));
        }
        
        answer = Integer.parseInt(s);
        
        return answer;
    }
}
```
