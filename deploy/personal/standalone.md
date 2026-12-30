# 🐳 Docker 실행 가이드

🔗 Docker로 **EatLog 매장 예약·웨이팅 및 AI 챗봇 서비스**를 실행하는 방법입니다.

---

## ⚠️ 실행 환경 안내 (필독)

| 환경 | 지원 범위 |
| --- | --- |
| Windows Docker Desktop (amd64) | ✅ 웹·API 실행 확인 |
| macOS (Apple Silicon) | ⚠️ ARM64 전용 이미지 없음 |
| Linux (arm64) | ⚠️ ARM64 전용 이미지 없음 |

---

## 🔧 사전 준비 (필수)

- Docker Desktop (Docker Compose 포함)
- Git Bash (Windows 기준)
- [배포용 compose.yaml](https://raw.githubusercontent.com/zsoo108/Eatlog/main/compose.yaml) 다운로드

**새 설치는 `.env` 없이 3단계로 진행할 수 있습니다.** AI·소셜 로그인은 2단계를 참고하세요.

---

## 0️⃣ 프로젝트 실행 폴더 생성

예시 폴더 `C:/project`를 만듭니다. 폴더 이름과 위치는 자유롭게 정할 수 있습니다.

---

## 1️⃣ compose.yaml 파일 다운로드

[GitHub에서 compose.yaml 다운로드](https://raw.githubusercontent.com/zsoo108/Eatlog/main/compose.yaml)

다운로드한 파일을 프로젝트 폴더에 넣습니다.

```text
C:/project
└─ compose.yaml
```

---

## 2️⃣ 환경 변수 설정 (선택)

### 2-1. .env 파일 생성

`compose.yaml`과 같은 폴더에 `.env` 파일을 만듭니다.

```text
C:/project
├─ compose.yaml
└─ .env
```

### 2-2. .env 파일 내용

아래 내용을 **한 번에 복사**한 뒤 사용할 기능의 키만 입력하세요. OpenAI 모델은 **GPT-6 Luna**를 추천합니다.

```dotenv
# OpenAI · 고객·매장 챗봇
OPENAI_API_KEY=
EATLOG_OPENAI_MODEL=gpt-6-luna

# Tavily · 매장 챗봇의 상권·메뉴 가격·외식 트렌드 조사
TAVILY_API_KEY=

# Google 로그인
EATLOG_GOOGLE_CLIENT_ID=
EATLOG_GOOGLE_CLIENT_SECRET=

# Kakao 로그인 및 외부 매장 검색 (REST API 키)
EATLOG_KAKAO_CLIENT_ID=
EATLOG_KAKAO_CLIENT_SECRET=

# Naver 로그인
EATLOG_NAVER_CLIENT_ID=
EATLOG_NAVER_CLIENT_SECRET=

# 선택 기능 · 최신 compose.yaml 필요
# Manus · 보고서 편집
MANUS_API_KEY=

# DeepSeek · 분석 검토 (사용 시 DEEPSEEK_ENABLED=true)
ORCAROUTER_API_KEY=
ORCAROUTER_BASE_URL=https://api.orcarouter.ai/v1
DEEPSEEK_ENABLED=false
DEEPSEEK_MODEL=deepseek/deepseek-v4.1-flash-1214-free

# Jev · 매장 챗봇 질문 분류 (사용 시 JEV_MODE=active)
OPENCODE_API_KEY=
JEV_MODE=off
```

---

## 3️⃣ Git Bash 실행

Docker Desktop을 켜고 `compose.yaml`이 있는 폴더에서 **Git Bash**를 엽니다.

---

## 4️⃣ 서버 최신 이미지 다운로드 및 실행

> **구버전 DB를 처음 이전할 때만** 기존 `POSTGRES_PASSWORD`와 `EATLOG_PERSON_KEY_SECRET`이 있는 원래 `.env`를 사용하세요.

```bash
docker-compose pull
docker-compose up -d --wait && start http://localhost/
```

새 DB는 `init`이 두 값을 자동 생성해 Docker 볼륨에 보관합니다. `init`이 `Exited (0)`으로 표시되면 정상입니다.

---

## 5️⃣ 실행 중인 서비스 중지

전체 종료

```bash
docker-compose down
```

컨테이너만 중지

```bash
docker-compose stop
```

---

## 6️⃣ 중지 후 다시 실행

```bash
docker-compose up -d --wait && start http://localhost/
```

---

## 7️⃣ 서비스 접속

Git Bash에서 실행하면 준비가 끝난 뒤 브라우저가 열립니다. 자동으로 열리지 않으면 [http://localhost/](http://localhost/)를 엽니다.

---

## 📌 참고 사항

- DB와 비밀값을 유지하려면 `docker-compose down -v`를 사용하지 마세요.
- `.env` 파일은 GitHub에 올리지 마세요.
- API 키는 반드시 **본인의 키**를 사용하세요.
- [소셜 로그인 및 예제 매장 설정 안내](https://github.com/zsoo108/Eatlog/blob/main/deploy/personal/README.md)
