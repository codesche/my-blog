---
title: "1. Tailwind CSS 소개"
description: "홈페이지에서는 Tailwind CSS를 다음과 같이 소개합니다."
tags: []
---
# 1. Tailwind CSS

홈페이지에서는 Tailwind CSS를 다음과 같이 소개합니다.

![Untitled](./image-01.png)

‘**HTML을 떠나지 않고** 빠르게 빌드하는 모던 웹사이트’라는 문구인데요. 말 그대로 CSS 문서로 가지 않고 오직 HTML 문서 내에서 웹 사이트 구축이 가능하게 만드는 것이 Tailwind의 목표라고 할 수 있습니다. 이것을 실현하기 위한 기법이 [utility-first](https://tailwindcss.com/docs/utility-first) 입니다. 미리 구현된 CSS를 사용하는거죠!

사이트에 들어가시면 이 문구 바로 아래 있는 사용 예를 보실 수 있습니다. CSS를 해보신 분이라면 해당 예만 보고도 어떻게 사용하는지 짐작하실 수 있으실 것입니다. 그정도로 쉽고, 빠르게 웹사이트 구축이 가능하다는 것이죠.

[Tailwind CSS - Rapidly build modern websites without ever leaving your HTML.](https://tailwindcss.com/)

만족도와 사용량을 보더라도 Tailwind의 관심도가 얼마나 올라가고 있는지를 볼 수 있습니다.

![](./image-03.png)

[https://2021.stateofcss.com/ko-KR/technologies/css-frameworks/](https://2021.stateofcss.com/ko-KR/technologies/css-frameworks/)

![](./image-04.png)

[https://2021.stateofcss.com/ko-KR/technologies/css-frameworks/](https://2021.stateofcss.com/ko-KR/technologies/css-frameworks/)

2022년 [카카오엔터테인먼트](https://fe-developers.kakaoent.com/2022/220303-tailwind-tips/)를 비롯한 여러 기업들이 Tailwind를 도입했다고 발표한 바 있습니다. 어떠한 점이 만족도를 높게 할까요?

1. 오직 HTML 문서만 보면 된다. 공식문서도 그렇게 만들어져 있다!
2. 클래스 이름을 고민할 필요가 없고, 협업에 있어서도 문제가 없다!
3. 유지보수에 용이하다!

# 2. 유료 컴포넌트

tailwindui에서는 컴포넌트를 사용할 수 있도록 UI를 제공합니다. 월 정액으로 사용할 수 있습니다.

[Tailwind UI](https://tailwindui.com/)

![](./image-05.png)

[https://tailwindui.com/pricing](https://tailwindui.com/pricing)

# 3. 공식 유튜브 채널

- 각 종 튜토리얼을 보실 수 있습니다.

[Tailwind Labs](https://www.youtube.com/c/TailwindLabs)

# 4. VSC Extension

- Tailwind CSS Intellisense
    - 자동완성이 잘 작동하지 않는 이슈가 있습니다. 만약 잘 작동하지 않는다면 아래 언급된 `HTML CSS Support` Extension을 설치해주세요.\
        [Tailwind CSS IntelliSense - Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=bradlc.vscode-tailwindcss)
        
        [Editor Setup - Tailwind CSS](https://tailwindcss.com/docs/editor-setup)
        
    - 참고사항 : JetBrains IDE 사용시 `@apply` 문법이 HTML 문서 내에서 사용 가능합니다.\
        ![Untitled](./image-02.png)
        

- HTML CSS Support로 자동완성 가능합니다.\
    [HTML CSS Support - Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=ecmel.vscode-html-css)
