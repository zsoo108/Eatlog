# EatLog | zsoo108/eatlog-backend

FastAPI로 매장 탐색, 예약, 웨이팅, AI 채팅 API를 제공한다. 시작할 때 PostgreSQL 스키마를 적용한다. [프론트엔드](https://hub.docker.com/r/zsoo108/eatlog-frontend)의 Nginx가 `/api/` 요청을 전달한다.

## Docker Compose로 실행하기

Docker Desktop을 실행하고 Windows 명령 프롬프트(CMD)를 연다. 아래 명령은 새 설치 기준이다. 웹과 API 중 어느 이미지에서 시작해도 같은 Compose 파일로 두 서비스와 PostgreSQL 17을 함께 실행한다.

### 1. 프로젝트 폴더 만들기

```cmd
mkdir C:\project\eatlog
cd /d C:\project\eatlog
```

### 2. GitHub에서 Compose 파일 받기

[개인 배포용 compose.yaml](https://github.com/zsoo108/Eatlog/blob/main/deploy/personal/compose.yaml)을 받는다. 저장소 루트의 개발용 파일은 PostgreSQL만 실행한다.

```cmd
curl.exe -fL -o compose.yaml https://raw.githubusercontent.com/zsoo108/Eatlog/main/deploy/personal/compose.yaml
```

다운로드에 실패하면 파일 접근 권한과 주소를 확인한다. 다음 단계는 다운로드가 성공한 뒤 진행한다.

### 3. 같은 폴더에 .env 만들기

아래 명령은 Windows PowerShell을 CMD에서 호출해 DB 비밀번호와 본인확인용 비밀키를 각각 생성한다. 기존 .env는 유지한다.

```cmd
powershell.exe -NoProfile -Command "if (!(Test-Path .env)) { $rng=[Security.Cryptography.RandomNumberGenerator]::Create(); function New-EatLogSecret { $b=New-Object byte[] 32; $rng.GetBytes($b); [BitConverter]::ToString($b).Replace('-','') }; [IO.File]::WriteAllLines((Join-Path (Get-Location) '.env'),[string[]]@(('POSTGRES_PASSWORD=' + (New-EatLogSecret)),('EATLOG_PERSON_KEY_SECRET=' + (New-EatLogSecret)))); $rng.Dispose() }"
```

기본 실행에는 이 두 값이 필요하다. AI를 사용하려면 `notepad .env`로 파일을 열어 아래 항목에 실행하는 사람의 키와 사용 가능한 모델 ID를 입력한다. Tavily는 웹 검색에 사용한다.

```dotenv
OPENAI_API_KEY=
EATLOG_OPENAI_MODEL=
TAVILY_API_KEY=
```

.env는 공개하거나 Git에 올리지 않는다. 기존 DB 사용 중에는 생성한 두 값을 유지한다.

### 4. 실행하고 접속하기

```cmd
docker compose config -q
docker compose pull
docker compose up -d --wait
docker compose ps
start http://localhost
```

[웹 화면](http://localhost/)과 [API 상태](http://localhost/api/health)를 확인한다. 80번 포트가 비어 있어야 한다. 이미지가 없다면 `up`이 자동으로 내려받으므로 최초 실행 시 `pull`은 생략할 수 있다.

### 처음 실행할 때

새 DB에는 가상 매장과 계정이 없다. 매장 사진과 예제 데이터, 소셜 가입용 가상 인증 코드를 준비하려면 [개인 배포 안내](https://github.com/zsoo108/Eatlog/blob/main/deploy/personal/README.md)를 참고한다. 시드 작업에는 전체 저장소가 필요하다. 소셜 로그인은 개인 OAuth 앱 설정과 콜백 등록이 필요하다.

이 구성은 개인 PC의 localhost 전용이다. 종료할 때는 같은 폴더에서 `docker compose down`을 실행한다. DB와 미디어를 보존하려면 `-v`를 붙이지 않는다.
