<div align="center">

# 🍽️ EatLog

**고객의 맛집 탐색부터 매장의 예약·웨이팅 관리까지**

[🌐 웹에서 체험하기](https://eatlog-jisoo.vercel.app/)　·　[📄 compose.yaml 열기](compose.yaml)　·　[📖 Docker 실행 가이드](deploy/personal/standalone.md)

</div>

---

## 👋 EatLog 소개

**EatLog(잇로그)**는 고객의 식당 예약과 매장의 손님 관리를 연결하는 웹 서비스입니다. 고객이 예약한 시간과 인원은 매장의 예약 목록에 반영되고, 매장에서 대기 고객을 호출하면 고객은 자신의 화면에서 호출 상태를 확인할 수 있습니다.

한 계정으로 고객 모드와 매장 모드를 오갈 수 있습니다. 매장 모드에서는 소속과 역할에 따라 허용된 매장의 업무만 처리할 수 있습니다.

### 🖥️ 주요 화면

<table>
  <thead>
    <tr><th width="240">고객 · 좌석 선택</th><th width="720">매장 · 운영 대시보드와 AI 매출 분석</th></tr>
  </thead>
  <tbody>
    <tr>
      <td align="center"><a href="docs/previews/eatlog-seat.webp"><img src="docs/previews/eatlog-seat.webp" width="210" alt="고객이 EatLog AI에서 예약 가능한 테이블을 선택하는 화면"></a></td>
      <td align="center"><a href="docs/previews/eatlog-sales.webp"><img src="docs/previews/eatlog-sales.webp" width="622" alt="매장 대시보드에서 최근 7일간의 방문 건수와 결제액을 확인하는 화면"></a></td>
    </tr>
  </tbody>
</table>

### 🍴 고객 모드 · 식당을 찾고 방문하기

1. **매장 탐색**　지역과 음식 종류, 가격대로 매장을 찾고 메뉴와 사진을 살펴봅니다.
2. **예약과 웨이팅**　방문 날짜와 인원에 맞는 시간과 좌석을 확인해 예약하거나, 웨이팅에 등록한 뒤 대기 순서와 호출 상태를 확인합니다.
3. **방문 기록**　지난 방문 내역에서 다시 가고 싶은 식당을 찾고, 보유한 쿠폰과 멤버십 혜택을 확인합니다.

### 🏪 매장 모드 · 예약부터 단골 관리까지

- **예약과 대기 관리**　시간대별 예약 인원과 대기 목록을 확인하고, 자리가 나면 다음 손님을 호출합니다.
- **고객 관리(CRM)**　고객별 방문 기록과 멤버십, 문의 처리 내역을 함께 살펴봅니다.
- **운영 분석**　예약과 실제 방문을 구분해 집계하고, 기간별 방문 인원과 매출을 비교합니다.

### 💬 AI 챗봇에 이렇게 물어보세요

챗봇은 고객 본인의 이용 기록이나 운영자가 조회할 수 있는 매장 데이터를 바탕으로 답합니다. 매장 모드에서는 대화에서 확인한 내용을 보고서로 저장할 수도 있습니다.

<table>
  <thead>
    <tr><th align="left" width="220">모드</th><th align="left" width="740">질문 예시</th></tr>
  </thead>
  <tbody>
    <tr><td>🍴 고객</td><td>“내 예약은 몇 시야?”<br>“지금 내 앞에 몇 팀 남았어?”</td></tr>
    <tr><td>🏪 매장</td><td>“오늘 예약한 손님은 몇 명이야?”<br>“지난주와 비교해서 이번 주 방문 인원이 얼마나 달라졌어?”</td></tr>
  </tbody>
</table>

## 🐳 Docker 실행 가이드

### 1️⃣ 실행 폴더 준비

1. Docker Desktop을 켜고 실행 폴더를 만드세요. 예시 폴더는 `C:/project`입니다.
2. [**compose.yaml 열기**](compose.yaml)를 클릭한 뒤 파일 오른쪽 위의 **⬇ Download raw file** 버튼을 누르세요.
3. 내려받은 `compose.yaml`을 실행 폴더에 넣으세요.

### 2️⃣ API 키 설정

AI 챗봇·보고서, 소셜 로그인, 외부 매장 검색을 사용하려면 `compose.yaml` 옆에 `.env` 파일을 만드세요. 기본 화면만 확인하려면 **3단계**로 이동하세요.

```text
C:/project
├─ compose.yaml
└─ .env
```

<details>
<summary><strong>🔑 .env 전체 예시 펼치기 · 한 번에 복사</strong></summary>

아래 내용을 한 번에 복사하고 사용할 기능에 본인의 키를 입력하세요. OpenAI 추천 모델은 **GPT-6 Luna**입니다. 키가 담긴 `.env` 파일은 다른 사람과 공유하지 마세요.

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

소셜 인증에 성공하면 처음에는 고객으로 자동 가입되고, 다음부터는 같은 계정으로 로그인됩니다. 가상 인물 코드는 필요 없습니다.

소셜 로그인을 사용하려면 각 서비스의 개발자 콘솔에서 `.env`에 입력한 키와 같은 앱에 아래 복귀 주소를 등록하세요.

| 서비스 | Docker용 리다이렉트 URI |
| --- | --- |
| Google | `http://localhost/auth/google/callback` |
| 네이버 | `http://localhost/auth/naver/callback` |
| 카카오 | `http://localhost/auth/kakao/callback` |

[소셜 로그인 설정 방법](deploy/personal/README.md)

</details>

### 3️⃣ 서비스 실행

1. Docker Desktop을 실행합니다.
2. 파일 탐색기에서 `compose.yaml`을 저장한 폴더(예시 `C:\project`)를 엽니다.
3. 폴더 안의 빈 곳을 우클릭하고 **Open Git Bash here**를 선택합니다. 메뉴가 보이지 않으면 **더 많은 옵션 표시**를 누릅니다.
4. 열린 **Git Bash 창의 `$` 뒤에** 아래 명령어를 한 줄씩 붙여넣고 **Enter**를 누릅니다. 첫 번째 명령이 끝나면 두 번째 명령을 입력합니다.

```bash
docker-compose pull
docker-compose up -d
```

**🌐 접속하기**　서버가 준비되면 브라우저에서 [http://localhost/](http://localhost/)를 여세요.

<details>
<summary><strong>⏯️ 중지 · 종료 · 다시 실행</strong></summary>

<table>
  <thead>
    <tr><th align="left" width="220">작업</th><th align="left" width="740">명령어</th></tr>
  </thead>
  <tbody>
    <tr><td>일시 중지</td><td><code>docker-compose stop</code></td></tr>
    <tr><td>종료</td><td><code>docker-compose down</code></td></tr>
    <tr><td>다시 실행</td><td><code>docker-compose up -d</code></td></tr>
  </tbody>
</table>

저장된 매장·예약·사진과 인증 정보를 유지하려면 종료 명령에 `-v`를 붙이지 마세요.

</details>

**Docker Hub**　[프론트엔드](https://hub.docker.com/r/zsoo108/eatlog-frontend) · [백엔드](https://hub.docker.com/r/zsoo108/eatlog-backend)

---

## ❓ 자주 묻는 질문

<details>
<summary><strong>설치 없이 EatLog를 둘러볼 수 있나요?</strong></summary>

[웹에서 바로 체험](https://eatlog-jisoo.vercel.app/)을 열면 됩니다. 내 PC에서 데이터를 따로 관리하고 싶다면 Docker로 실행하세요. 웹과 로컬의 계정·예약 기록은 서로 동기화되지 않습니다.

</details>

<details>
<summary><strong>API 키가 없어도 실행할 수 있나요?</strong></summary>

네. `compose.yaml`만으로 가상 매장 100곳과 메뉴·사진을 확인할 수 있습니다. 소셜 로그인, 외부 매장 검색, AI 챗봇과 보고서 기능은 사용할 서비스의 키를 `.env`에 입력한 뒤 `docker-compose up -d`를 다시 실행하세요.

</details>

<details>
<summary><strong>소셜 로그인에서 주소 오류가 나면 어디를 확인하나요?</strong></summary>

브라우저에서 [http://localhost/](http://localhost/)로 접속했는지 확인하세요. 각 개발자 콘솔에서 `.env`의 키를 발급한 앱을 열고, [Docker 실행 가이드](deploy/personal/standalone.md)의 복귀 주소와 등록된 주소가 정확히 일치하는지 비교하세요. `localhost`와 `127.0.0.1`은 서로 다른 주소입니다.

</details>

<details>
<summary><strong>Docker를 종료하면 예약 기록도 사라지나요?</strong></summary>

`docker-compose down`으로 종료하면 데이터가 남습니다. 같은 폴더에서 `docker-compose up -d`를 실행하면 이어서 사용할 수 있습니다. `down -v`는 데이터가 저장된 볼륨까지 삭제하므로 주의하세요.

</details>

## 🛠️ 기술 스택

<table>
  <thead>
    <tr><th align="left" width="220">구분</th><th align="left" width="740">사용 기술</th></tr>
  </thead>
  <tbody>
    <tr><td>프론트엔드</td><td>React · TypeScript · MUI · Vite</td></tr>
    <tr><td>백엔드</td><td>Python · FastAPI · psycopg</td></tr>
    <tr><td>데이터베이스</td><td>PostgreSQL</td></tr>
    <tr><td>웹 배포</td><td>Vercel · Railway</td></tr>
    <tr><td>로컬 실행</td><td>Docker Compose · Nginx</td></tr>
  </tbody>
</table>

## 💻 개발 환경

<details>
<summary><strong>소스 코드로 실행하기 · VS Code와 PowerShell</strong></summary>

개발에 필요한 도구는 Python 3.12 이상, [uv](https://docs.astral.sh/uv/), Node.js 20.19 이상 또는 22.12 이상, npm입니다. PostgreSQL 개발 컨테이너를 쓰려면 Docker Desktop이 필요합니다. Windows PowerShell에서 `npm` 스크립트 실행이 막히면 아래처럼 `npm.cmd`를 사용합니다.

1. VS Code에서 저장소 루트 폴더를 열고 권장 확장을 설치합니다.
2. 인증 API와 DB를 실행할 때 루트의 `docker compose -f compose.dev.yaml up -d postgres`를 실행하고 `.env.example`을 참고해 환경 변수를 설정합니다. 인증 마이그레이션·가상 계정 시드 실행 순서는 [인증 구현 현황](docs/architecture/auth-implementation.md)에 있습니다. 예시 DB 비밀번호는 로컬 개발용입니다.
3. API 터미널에서 다음 명령을 실행합니다.

   ```powershell
   Set-Location apps/api
   uv sync --locked
   Get-Content ../../.env | ForEach-Object { if ($_ -match '^([A-Z][A-Z0-9_]*)=(.*)$') { [Environment]::SetEnvironmentVariable($matches[1], $matches[2], 'Process') } }
   uv run uvicorn eatlog_api.main:app --reload --port 8000
   ```

   로컬 `.env`에는 `DATABASE_URL`, 32자 이상 무작위 `EATLOG_PERSON_KEY_SECRET`, mock 가입 시 `EATLOG_AUTH_DEV_MODE=1`, HTTP 테스트용 `EATLOG_COOKIE_SECURE=0`을 설정합니다. AI 채팅의 실제 모델 응답을 시험하려면 서버 전용 `OPENAI_API_KEY`와 개발용 `EATLOG_OPENAI_MODEL`도 설정하고 API를 다시 시작합니다. 모델 선정은 아직 팀 확정 사항이 아닙니다. 기존 로컬 계정의 소셜 이전이 필요할 때만 `EATLOG_LEGACY_AUTH_ENABLED=1`을 추가합니다. 실제 값과 `.private/mock-auth-fixtures.json`은 커밋하지 않습니다. `http://127.0.0.1:8000/health`에서 프로세스 상태를 확인합니다. `/docs`는 현재 정의된 API만 보여 줍니다.

4. 별도 터미널에서 웹 앱을 실행합니다.

   ```powershell
   Set-Location apps/web
   npm.cmd ci
   npm.cmd run dev
   ```

   `http://localhost:5173`에서 로그인 화면을 봅니다. 소셜 로그인 테스트 중에는 브라우저 주소와 OAuth 콜백 모두 `localhost`를 사용해야 세션 쿠키가 같은 호스트에 남습니다. 웹 개발 서버는 `/api` 요청을 기본 8000번 포트로 전달하고, 다른 포트를 쓰는 경우 개인 `apps/web/.env`의 `EATLOG_API_PROXY_TARGET`을 읽습니다. 비로그인 상태에서는 고객·CRM 화면을 열지 않습니다.

팀원이 최신 `main`을 받은 뒤 따라 할 Git·DB·제공자 설정·담당별 확인 절차는 [2026-12-04 소셜 인증 인계](docs/team/social-auth-handoff-2026-12-04.md)에 있습니다. 각자 API 포트가 다를 때의 웹 프록시·콜백 설정은 [2026-12-07 로그인 환경 인계](docs/team/login-environment-handoff-2026-12-07.md)를 따릅니다.

</details>

<details>
<summary><strong>📁 프로젝트 폴더 구조</strong></summary>

<table>
  <thead>
    <tr><th align="left" width="220">경로</th><th align="left" width="740">책임</th></tr>
  </thead>
  <tbody>
    <tr><td><code>apps/web/</code></td><td>단일 React·TypeScript·MUI 웹 앱. 고객·매장 영역과 공통 모드 전환·테마</td></tr>
    <tr><td><code>apps/api/</code></td><td>단일 FastAPI 앱. 업무 도메인별 모듈은 <a href="docs/architecture/module-map.md">모듈 지도</a>에 정의</td></tr>
    <tr><td><code>packages/contracts/</code></td><td>OpenAPI 원본과 파생 TypeScript 타입의 관리 위치</td></tr>
    <tr><td><code>database/reference/</code></td><td>Notion 논리 ERD와 확보한 원본 자료</td></tr>
    <tr><td><code>database/migrations/</code><br><code>database/seeds/</code></td><td>DB 스키마 변경과 가상 데이터</td></tr>
    <tr><td><code>docs/sources/</code></td><td>Notion 출처·확인 상태</td></tr>
    <tr><td><code>docs/requirements/</code><br><code>docs/flows/</code><br><code>docs/architecture/</code><br><code>docs/decisions/</code><br><code>docs/team/</code></td><td>요구사항 추적, 흐름, 설계, 미결정 사항, 협업 규칙</td></tr>
    <tr><td><code>tests/</code><br><code>scripts/</code></td><td>검증과 개발 보조 도구</td></tr>
  </tbody>
</table>

</details>

## 📚 프로젝트 문서

<table>
  <thead>
    <tr><th align="left" width="220">주제</th><th align="left" width="740">문서</th></tr>
  </thead>
  <tbody>
    <tr><td>기획</td><td><a href="docs/requirements/traceability.md">기능 추적표</a> · <a href="docs/requirements/wireframe-reconciliation.md">와이어프레임 대조표</a> · <a href="docs/architecture/design-system.md">디자인 시스템</a></td></tr>
    <tr><td>데이터와 권한</td><td><a href="docs/architecture/data-model.md">데이터 모델</a> · <a href="docs/architecture/access-control.md">권한 원칙</a> · <a href="database/seeds/persona-scenarios.md">가상 매장 유형</a></td></tr>
    <tr><td>인증</td><td><a href="docs/architecture/auth-contract.md">공통 인증 계약</a> · <a href="docs/architecture/auth-implementation.md">인증 구현 현황</a></td></tr>
    <tr><td>팀 협업</td><td><a href="docs/team/roles.md">담당 업무</a> · <a href="docs/team/development-pipeline.md">개발 순서</a> · <a href="docs/decisions/tooling.md">개발 도구 선택</a></td></tr>
    <tr><td>참고 자료</td><td><a href="docs/sources/index.md">출처 목록</a> · <a href="docs/decisions/open-questions.md">결정 목록</a></td></tr>
  </tbody>
</table>
