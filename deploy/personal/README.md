# EatLog 개인 PC용 Docker 배포

저장소 루트에서 PowerShell로 실행한다. 팀 환경과 개발 DB는 사용하지 않는다.
다른 PC에서는 이 폴더의 compose.yaml만 복사한 뒤 해당 폴더에서 첫 줄을 건너뛰고 실행한다.
Docker Desktop과 Python이 필요하다. Python은 최초 비밀값 생성에만 사용한다.

```powershell
Set-Location deploy/personal
if (!(Test-Path .env)) {
    python -c "import secrets; f=open('.env','x'); print('POSTGRES_PASSWORD='+secrets.token_hex(32), 'EATLOG_PERSON_KEY_SECRET='+secrets.token_hex(32), sep=chr(10),file=f); f.close()"
}
docker compose config -q
docker compose pull
docker compose up -d --wait
docker compose ps
curl.exe -fsS http://localhost/api/health
```

[웹](http://localhost/)은 127.0.0.1의 80번 포트에만 바인딩한다. HTTP용 쿠키 설정이므로 외부에 공개하지 않는다.
Nginx가 React 정적 파일을 제공하고 /api 접두사를 제거해 FastAPI로 전달한다.
OAuth 콜백은 상태 쿠키 경로에 맞춰 /auth/{provider}/callback 경로를 유지한다.
API는 PostgreSQL 준비 후 스키마를 적용한다. API 복제본은 하나만 실행한다.

개인 .env는 이 폴더에서만 관리한다. 루트 .env를 복사하지 않는다. 기존 볼륨을 재사용할 때 비밀번호와 개인 식별용 키를 유지한다.
Compose는 셸 환경변수를 우선하므로 팀 키가 설정된 셸에서는 실행하지 않는다.
기본 DB는 비어 있다. 매장 데이터와 이미지, OAuth 앱, AI 키는 자동으로 가져오지 않는다.
필요한 개인 설정만 compose.yaml의 변수명에 맞춰 추가한다. 소셜 앱에는 공급자별로
http://localhost/auth/google/callback 등의 콜백도 등록해야 한다.

이 폴더에서 `docker compose down`으로 중지한다. 데이터와 미디어 볼륨을 유지하려면 -v 옵션을 사용하지 않는다.

## 개인 PC에서 가상 매장과 가입 코드 준비

이 단계는 저장소 전체가 있는 PC에서 실행한다. 작업 폴더는 `deploy/personal`이다.
스크립트는 개인 DB의 식별자를 확인하고 개인 볼륨에 가상 매장과 메뉴 사진을 등록한다.
시드 소유권 기록과 가상 본인확인 코드는 이 폴더의 Git 제외 경로인 `.private`에 보관한다.
DB와 함께 보관하고 이미지와 저장소에는 포함하지 않는다.

```powershell
./seed.ps1
```

소셜 가입 실습 시에만 개인 .env에 `EATLOG_AUTH_DEV_MODE=1`을 추가한다.
기존 계정과 매장 권한은 가져오지 않는다. 로컬 비밀번호 로그인은 계속 꺼 둔다.

```powershell
docker compose up -d --wait
./seed.ps1 -SignupOnly
```

소셜 앱에 아래 콜백을 등록하고 로그인 후 신규 가입 화면에서
`.private/signup.json`의 미사용 코드 하나를 입력한다. 가상 인물당 가입은 1회다.

- Google `http://localhost/auth/google/callback`
- 네이버 `http://localhost/auth/naver/callback`
- 카카오 `http://localhost/auth/kakao/callback`

AI는 개인 .env에서 OPENAI_API_KEY, EATLOG_OPENAI_MODEL, TAVILY_API_KEY를 읽는다.
개인 .env를 변경한 뒤 `docker compose up -d --wait`로 반영한다.
루트 개발 환경의 .env를 변경해도 개인 환경은 자동 갱신되지 않는다.

## 공개 이미지 갱신

저장소 루트에서 빌드한다. Dockerfile별 허용 목록을 유지하고 공개 가능한 코드와 정적 파일만 포함됐는지 확인한다.
아래 push는 개인 Docker Hub의 공개 latest 태그를 갱신한다.

```powershell
docker build -f deploy/personal/api.Dockerfile -t zsoo108/eatlog-backend:latest .
docker build -f deploy/personal/web.Dockerfile -t zsoo108/eatlog-frontend:latest .
docker push zsoo108/eatlog-backend:latest
docker push zsoo108/eatlog-frontend:latest
```
