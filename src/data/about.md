## Information

- `Name` : Minsung Ha (하민성)
- `Nick` : codesche
- `Github`: [https://github.com/codesche](https://github.com/codesche)
- `LinkedIn`: [www.linkedin.com/in/](https://www.linkedin.com/public-profile/settings?trk=d_flagship3_profile_self_view_public_profile)
- `Brunch`: [https://brunch.co.kr/@codesche](https://brunch.co.kr/@codesche)

## Career

- **[2026.10 ~ 현재]** [**`네오소프트뱅크`**](https://www.neochart.co.kr/) - EMR 개발자
- **[2026.06 ~ 현재]** [**`패스트캠퍼스`**](https://fastcampus.co.kr/event_online_couponpack_2607) - 대기업 AI 강화교육 임직원 대상 코칭 및 보조
- **[2025.12 ~ 2026.05][`휴니버스글로벌`](https://huniverse.co.kr/)** - PHIS 사업부 운영팀 개발자
- **[2023.05 ~ 2024.05]** [**`Dmove`**](https://www.dmove.co.kr/main) - Atlassian Solution Engineer
- **[2020.03 ~ 2022.08]** [**`ACK`**](https://www.ack.co.kr/) - LIS Interface Developer

## Work Experience

### **(주)휴니버스글로벌 | PHIS 사업부 운영팀 개발자 (2025. 12 ~ 2026. 05)**

- 3개 병원의 EMR 파트 담당 (SM 업무)
- 음성인식 솔루션(Dr. Pencil) 연동, 클립보드 SOAP 기록지 내용을 EMR 서식에 적용
- 불필요한 로그 제거 및 캐싱 적용을 통한 EMR 화면 로딩 속도 개선
- Claude AI를 활용하여 성장발육곡선 데이터 불일치 문제 분석 및 신규 개발 방향 도출

### **(주)디무브 | 아틀라시안 솔루션 엔지니어 (2023. 05 ~ 2024. 05)**

- 아틀라시안 제품 설치 및 구성에 대한 기술지원과 서비스 데스크 업무 수행
- 아틀라시안 제품 및 솔루션 관련 기술 문서 작성
- Jira와 Confluence를 활용한 애자일 기반의 프로세스 협업 및 일정 관리
- 클라우드 마이그레이션 프로젝트 수행 - Jira, Conflunece 의 대용량 데이터 처리 경험 보유

### **(주)에이씨케이 | LIS 인터페이스 개발자 (2020. 03 ~ 2022. 08)**

- .NET/C# 을 활용하여 국내 병원, 의료재단의 진단검사장비 인터페이스 개발
- 병원 EMR 시스템과 진단검사장비 및 인터페이스 간의 데이터 연동 (환자정보 및 검사 데이터)
- 서로 다른 개발 환경과 요구사항을 고려한 병원 데이터베이스 및 병원 EMR API 연동
- 장비코드, 결과코드 등 장비와 전산에 설정된 정보를 반영하여 인터페이스 개발 로직 설계
- 온프레미스 환경에서의 인터페이스 사용을 위한 DB, 서버 등의 인프라 구축
- 인터페이스를 Sysmex WAM, Biorad QC, M2I QC 등의 외부 솔루션과 연동

## Project

### **야놀자 클라우드 마이그레이션 (2023. 11 ~ 2024. 03)**

- **Jira, Confluence 및 Add-on(3rd Party 앱) 데이터 95% 이상 이관 완료**
    - 마이그레이션 가능 여부 데이터 구분 및 시뮬레이션을 통한 테스트/운영 환경 시나리오 구상
    - 아틀라시안 본사 엔지니어와 Add-on 벤더사 측과 협의하여 마이그레이션 작업 진행
    - 온프레미스 Data Center 버전의 Jira 20GB, Confluence 4TB 데이터를 Cloud 환경으로 이관

### **이기은진단검사의학과 Covid-19 검사 시스템 구축 (2022. 04 ~ 2022. 06)**

- **15대의 검사 장비에서 FTP 통신으로 전송되는 CSV 데이터를 파싱하여 DB로 전송**
    - Covid 검사 시약별로 출력 양식이 다른 데이터를 검사 완료 후 자동 일괄 등록할 수 있는 로직 구현
- **수동 검사 방식을 자동 검사 방식으로 변경하여 검사 소요시간 50% 이상 단축**
    - 수기로 검사결과를 등록하는 기존 검사 방식에서 자동 검사 방식으로 변경하여 검사 속도 개선에 기여
    - 검체량이 많은 경우를 고려해 취합검사 방식을 도입하여 검사 시간을 단축할 수 있는 로직 구현
- **질병관리청 인증 심사 기준에 부합한 검사 결과지 생성 기능 개발**
    - Microsoft.Office.Interop.Excel 라이브러리를 이용하여 인증 심사 기준에 따른 검사 결과지를 자동으로 생성 및 출력하는 기능을 개발

### **국군양주병원 Covid-19 검사 시스템 구축 (2022. 02 ~ 2022. 03)**

- **폐쇄망 환경에서 보안 이슈로 인해 RS-232 통신 방식을 적용하여 검사 결과 데이터를 인터페이스로 전송**
    - 군 보안 프로그램에서 FTP 통신을 차단하는 문제로 인해 별도의 인터페이스 개발 후 통신방식을 변경하여 RS-232 통신이 가능하도록 하여 검사 결과 출력
- **국군병원 최초 Covid-19 검사 인터페이스 구축, 검사 자동화 체계 마련**
    - 일반 병원과는 다른 형태의 검사 방식으로 인해 사용자 요구사항에 부합한 취합검사 방식 도입
    - 일반검사와 취합검사 데이터를 구분하여 병원 EMR에 전송할 수 있는 UI 화면 및 백엔드 로직 구현
    - 수기로 검사결과를 등록하는 기존 검사 방식에서 자동 검사 방식으로 변경하여 검사 소요 시간 30% 단축

### **공군 항공우주의료원 혈액파트 진단검사장비 인터페이스 개발 (2021. 06 ~ 2021. 06)**

- **검사장비 특성을 반영하여 ASTM 프로토콜을 활용한 인터페이스 개발**
    - ASTM 프로토콜의 데이터 형식을 참고한 데이터 파싱 처리
    - 프로토콜 버전을 구분하여 검사장비의 프로토콜 설정 및 인터페이스 통신에 적합한 타임아웃 수치 설정
- **일반검체와 QC검체의 바코드 형식을 고려하여 일반 검사와 QC 검사의 구분이 가능한 개발 로직 구현**
    - 해당 검체들의 형식이 다른 점을 고려하여 조건문을 통해 일반/QC 검사 결과를 병원 EMR에 자동 등록
    - 인터페이스 UI에 색상을 다르게 적용하여 일반 검사와 QC 검사의 구분을 시각적으로 표현
    - 기존에 수기로 진행했던 QC 검사 방식을 자동 검사 방식으로 변경하여 검사 소요 시간 20% 단축

### **의정부을지병원 진단검사의학과 차세대 전산 구축 프로젝트 (2020. 12 ~ 2021. 04)**

- **회사 솔루션인 SmartQC를 연동하여 QC 검사가 가능한 인터페이스 개발**
    - 검사 파트별로 할당된 코드와 전산에 등록된 장비코드를 적용하여 QC 검사 로직 구현
    - 검사장비 특성을 반영하여 ASTM, HL7 프로토콜을 활용한 데이터 파싱 처리
- **MAST 108종 알레르기 검사 장비 인터페이스 개발**
    - 장비에서 오더를 받기 위한 인터페이스를 별도로 개발하여 LIS 인터페이스와 연동 가능하도록 구현
    - 사용자 요구사항을 반영하여 검사 기준에 부합하는 결과 양식 변환 로직 구현
- **분자유전 파트의 Covid-19 검사 장비 인터페이스 개발**
    - 병원 EMR에 등록된 Covid-19 검사코드별로 검체 조회 가능한 쿼리 작성
    - DB 칼럼 속성을 반영하여 데이터 길이와 형식에 부합한 검사결과 데이터로 변환하여 병원 EMR에 등록

## Tech Stack

### **Backend Engineering**

- WebSocket(STOMP) 기반 실시간 채팅 구현, JWT Handshake 인증 + Heartbeat로 세션 안정화
- Redis 기반 분산 세션 관리로 접속자/TTL·유령 세션 자동 정리 및 Pub/Sub을 통한 
실시간 브로드캐스트 구현
- 글로벌 서비스 확장과 보안을 위한 UUID v7 기반 ID 체계와 Instant 시간 표준화 도입 및 비속어 필터링 구현
- Spring Batch의 Chunk-Oriented Processing 방식을 적용하여 OpenAPI 데이터를 배치 단위로 분할 처리
- 확장성과 안정성을 고려하여 Redis Pub/Sub에서 Kafka 마이그레이션을 통한 이벤트 기반 아키텍처 개선

### **Software Development**

- K6 부하테스트로 WebSocket 300명 동시접속 성능 검증 및 Grafana 모니터링
- JUnit5 + Mockito 등을 활용하여 43개 테스트 파일, 220개 테스트 케이스 작성
- JaCoCo 기반 테스트 작성 및 핵심 도메인의 테스트 커버리지 80% 이상 달성
- 프로젝트 진행에 앞서 [**POC**](https://github.com/orgs/DungeonTalk/repositories)를 진행한 이후에 기술 적용 여부 판단

### **DevOps & Cloud Engineering**

- Jenkins와 Github Actions, Discord WebHook을 활용한 CI/CD 구축 및 배포 자동화
- AWS(EC2, RDS, S3, Route53) 구축 및 운영, Nginx Reverse Proxy + HTTPS(Let’s Encrypt) 적용
- ELK(Logstash/Filebeat) + Prometheus/Grafana로 로그·지표 모니터링 대시보드 운영
- 배포 자동화에 필요한 Dockerfile, Docker-compose 구성을 통한 다중 컨테이너 생성

## Education

- 멋쟁이사자처럼 백엔드 단기 심화과정 5기 (2025. 06 ~ 2025. 08)
    - DungeonTalk 최우수 프로젝트 상 수상
        - 참고링크:
            - 팀 위키: [**https://github.com/DungeonTalk/dungeontalk-backend/wiki**](https://github.com/DungeonTalk/dungeontalk-backend/wiki)
            - 영상 링크: [**https://www.youtube.com/watch?v=ZYNgE8trn2k&feature=youtu.be**](https://www.youtube.com/watch?v=ZYNgE8trn2k&feature=youtu.be)
    - MoodBook 프로젝트 진행
        - 팀 위키: [**https://github.com/moodbook-space/moodbook-backend/wiki**](https://github.com/moodbook-space/moodbook-backend/wiki)
    - 개근 상 수상
- KOSTA Java Cloud 기반 백엔드 개발자 양성과정 (2024. 06 ~ 2024. 11)
    - DoDream 최우수 프로젝트 상 수상
        - 팀 위키: [**https://github.com/DoDreamTeam/Backend/wiki**](https://github.com/DoDreamTeam/Backend/wiki)
        - 발표 링크: [**https://www.youtube.com/watch?v=nScRgV9TfKM&t=223s**](https://www.youtube.com/watch?v=nScRgV9TfKM&t=223s)
    - 우수 훈련생 선정
    - 참고 링크:
        - [**https://kostaswedu.co.kr/32/?q=YToxOntzOjEyOiJrZXl3b3JkX3R5cGUiO3M6MzoiYWxsIjt9&bmode=view&idx=127604592&t=board**](https://kostaswedu.co.kr/32/?q=YToxOntzOjEyOiJrZXl3b3JkX3R5cGUiO3M6MzoiYWxsIjt9&bmode=view&idx=127604592&t=board)
    - 발표 링크:
        - [**https://www.youtube.com/watch?v=nScRgV9TfKM**](https://www.youtube.com/watch?v=nScRgV9TfKM)
- 제로베이스 백엔드 개발자 교육과정 (2022. 09 ~ 2023. 03)
    - Lazier 프로젝트 5기 백엔드 스쿨 최우수 프로젝트 선정
        - 팀 위키: [**https://github.com/Lazy-Board**](https://github.com/Lazy-Board)
        - Notion: [**https://shadow-monday-80d.notion.site/Lazier-10dfb232b0124c2887771d9f98a9d090**](https://app.notion.com/p/10dfb232b0124c2887771d9f98a9d090?pvs=21)
    - 참고 링크:
        - [**https://zero-base.oopy.io/be_project_2408**](https://zero-base.oopy.io/be_project_2408)
- 경기산업기술교육센터 스마트사물인터넷 교육과정 (2019. 09 ~ 2020. 01)
    - 스마트 홈을 주제로 한 I-HOME 프로젝트 진행
    - 참고 링크:
        - [**https://sniper4366.wixsite.com/smartunity**](https://sniper4366.wixsite.com/smartunity)
    - 발표 링크:
        - [**https://www.youtube.com/watch?v=o1r4KYXhKgk**](https://www.youtube.com/watch?v=o1r4KYXhKgk)
    - 경기도지사 상 수상
    - 중간평가 최우수상 수상

## Presentation & Reference

- [**입문자들을 위한 화이트보드 사용가이드**](https://dmove.tistory.com/entry/atlassian-meetup-review-240118)
- [**Hello Atlassian, 기다려온 미래 컨퍼런스**](https://dmove.tistory.com/entry/atlassian-event-240327)
- [**2015년도 국회의장배 스피치·토론대회 개최**](https://www.icouncil.kr/news/articleView.html?idxno=28760)

## Certificate

- **[2025.06]** 정보처리기사 필기 합격
- **[2024.10]** 리눅스마스터 2급, 한국정보통신진흥협회(KAIT)
- **[2023.06]** ITIL v4 foundation, PeopleCert
- **[2022.12]** SQLD, 한국데이터산업진흥원

### Etc

- **[2017.12]** 교내 도서관 문화행사 하반기 최다 다독상 수상
- **[2017.06]** 교내 도서관 문화행사 상반기 최다 다독상 수상
- **[2015.07]** 국회의장배 ‘인성’ 스피치 대회 전국 예선 진출