# 🐳 EatLog Docker 실행 가이드

웹·API·PostgreSQL을 내 PC에서 실행합니다. **새 설치는 `compose.yaml` 하나면 됩니다.** DB 비밀번호는 자동 생성됩니다. 개인 배포의 가상 매장 100곳은 포함되지 않습니다.

## 🔧 사전 준비

- Docker Desktop 실행, Git Bash
- [compose.yaml 다운로드](https://raw.githubusercontent.com/zsoo108/Eatlog/main/deploy/personal/compose.yaml)
- 선택 · AI, 소셜 로그인, 외부 매장 검색은 [환경 변수 예시](https://github.com/zsoo108/Eatlog/blob/main/deploy/personal/standalone.md)를 복사해 같은 폴더의 `.env`에 필요한 키만 입력하세요.

## 1️⃣ 실행

`compose.yaml`이 있는 폴더에서 Git Bash를 엽니다.

```bash
docker-compose pull
docker-compose up -d
```

## 2️⃣ 접속

**[http://localhost/](http://localhost/)**

## 3️⃣ 종료 및 재실행

- 종료 · `docker-compose down`
- 재실행 · `docker-compose up -d`

구버전 DB를 처음 이전할 때는 기존 `.env`가 필요합니다. DB와 인증 정보를 보존하려면 `down -v`를 사용하지 마세요.
