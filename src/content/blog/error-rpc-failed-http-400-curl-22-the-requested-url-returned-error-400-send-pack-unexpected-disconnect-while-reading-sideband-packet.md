---
title: "error: RPC failed; HTTP 400 curl 22 The requested URL returned error: 400 send-pack: unexpected disconnect while reading sideband packet"
description: "너무 많은 이미지 혹은 동영상 들을 커밋하게 되면서 전송타이밍에 가능한 패킷용량을 초과하면 다음과 같은 에러가 발생한다. 따라서, 아래 명령어로 제한을 늘려주었더니 해결할 수 있었다."
pubDate: '2025-01-22'
tags: ["Git"]
---
- 너무 많은 이미지 혹은 동영상 들을 커밋하게 되면서 전송타이밍에 가능한 패킷용량을 초과하면 다음과 같은 에러가 발생한다. 따라서, 아래 명령어로 제한을 늘려주었더니 해결할 수 있었다.

```bash
git config http.postBuffer 524288000
git push origin main
```
