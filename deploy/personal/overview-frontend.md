# 🐳 EatLog Docker 실행 가이드

**공유형**은 가상 매장 100곳을 포함한 개인 웹 배포의 매장 목록과 사진을 그대로 보여줍니다. `.env`와 개인 API 키는 필요 없습니다.

Docker에서는 [프론트엔드](https://hub.docker.com/r/zsoo108/eatlog-frontend)만 실행합니다. Railway API가 Railway PostgreSQL에 연결됩니다. [백엔드 이미지](https://hub.docker.com/r/zsoo108/eatlog-backend)는 독립형에서 사용합니다.

## 🔧 사전 준비

- Docker Desktop 실행, Git Bash, 인터넷 연결
- [compose.shared.yaml 다운로드](https://raw.githubusercontent.com/zsoo108/Eatlog/main/deploy/personal/compose.shared.yaml)

## 1️⃣ 실행

`compose.shared.yaml`을 저장한 폴더에서 Git Bash를 엽니다.

```bash
docker-compose -f compose.shared.yaml pull
docker-compose -f compose.shared.yaml up -d
```

## 2️⃣ 접속

**[http://localhost:8180/](http://localhost:8180/)**

공개 매장 정보는 로컬에서 조회합니다. 소셜 로그인부터는 [개인 배포 사이트](https://eatlog-jisoo.vercel.app/)로 이동하며 예약 등 변경 사항은 공유 DB에 저장됩니다.

## 3️⃣ 종료 및 재실행

- 종료 · `docker-compose -f compose.shared.yaml down`
- 재실행 · `docker-compose -f compose.shared.yaml up -d`

---

**독립형**은 웹·API·DB를 모두 로컬에서 실행합니다. 공유 매장 데이터는 포함되지 않습니다. [독립형 실행 및 .env 설정](https://github.com/zsoo108/Eatlog/blob/main/deploy/personal/standalone.md)
