# EatLog 개인 PC용 Docker 배포

[Docker 실행 가이드](standalone.md) · 가상 매장 100곳과 메뉴·사진이 빈 DB에 자동 등록됩니다.

## Docker로 실행하기 (로컬 DB)

저장소 루트에서 PowerShell로 실행한다. 팀 환경과 개발 DB는 사용하지 않는다.
다른 PC에서는 이 폴더의 compose.yaml만 복사한 뒤 해당 폴더에서 첫 줄을 건너뛰고 실행한다.
기본 실행에는 Docker Desktop과 `compose.yaml`만 필요하다. AI·소셜 로그인을 쓸 때만 같은 폴더에 개인 `.env`를 둔다.

- 새 DB는 `init`이 DB 비밀번호와 본인 확인용 키를 자동 생성해 `credentials` 볼륨에 저장한다. `init`이 종료 코드 0으로 끝나면 정상이다.
- DB와 `credentials` 볼륨을 함께 보관한다. 비밀값을 확인하거나 공유할 필요가 없다.

```powershell
Set-Location deploy/personal
docker compose config -q
docker compose pull
docker compose up -d
docker compose ps
curl.exe --retry 10 --retry-connrefused --retry-delay 3 -fsS http://localhost/api/health
```

[웹](http://localhost/)은 127.0.0.1의 80번 포트에만 바인딩한다. HTTP용 쿠키 설정이므로 외부에 공개하지 않는다.
Nginx가 React 정적 파일을 제공하고 /api 접두사를 제거해 FastAPI로 전달한다.
OAuth 콜백은 상태 쿠키 경로에 맞춰 /auth/{provider}/callback 경로를 유지한다.
API는 PostgreSQL 준비 후 스키마를 적용한다. API 복제본은 하나만 실행한다.

개인 .env는 이 폴더에서만 관리한다. 루트 .env를 복사하지 않는다. 기존 볼륨을 재사용할 때 비밀번호와 개인 식별용 키를 유지한다.
Compose는 셸 환경변수를 우선하므로 팀 키가 설정된 셸에서는 실행하지 않는다.
API 시작 시 매장이 하나라도 있으면 자동 등록을 건너뛴다. OAuth 앱과 AI 키는 별도로 설정한다.
필요한 개인 설정만 compose.yaml의 변수명에 맞춰 추가한다. 소셜 앱에는 공급자별로
http://localhost/auth/google/callback 등의 콜백도 등록해야 한다.

이 폴더에서 `docker compose down`으로 중지한다. 데이터와 미디어 볼륨을 유지하려면 -v 옵션을 사용하지 않는다.

## 가상 매장과 가입 코드

가상 매장 등록에 별도 명령은 필요 없다. 등록 기록은 `seed_state` 볼륨에 저장한다.

소셜 가입 실습에는 저장소 전체가 필요하다. `deploy/personal` 폴더에서 진행한다. 소셜 가입 실습 시에만 개인 .env에 `EATLOG_AUTH_DEV_MODE=1`을 추가한다.
기존 계정과 매장 권한은 가져오지 않는다. 로컬 비밀번호 로그인은 계속 꺼 둔다.

```powershell
docker compose up -d
./seed.ps1 -SignupOnly
```

소셜 앱에 아래 콜백을 등록하고 로그인 후 신규 가입 화면에서
`.private/signup.json`의 미사용 코드 하나를 입력한다. 가상 인물당 가입은 1회다.

- Google `http://localhost/auth/google/callback`
- 네이버 `http://localhost/auth/naver/callback`
- 카카오 `http://localhost/auth/kakao/callback`

AI 및 소셜 로그인 설정은 [통합 .env 예시](standalone.md)를 참고한다.
개인 .env를 변경한 뒤 `docker compose up -d`로 반영한다.
루트 개발 환경의 .env를 변경해도 개인 환경은 자동 갱신되지 않는다.

## 가상 매장 포함 이미지 빌드

저장소 루트에서 다음 명령을 실행한다. API를 변경하면 먼저 demo.Dockerfile의 기반 이미지 다이제스트를 갱신하고 새 태그를 두 Compose 파일에 반영한다.

```powershell
docker build -f deploy/personal/demo.Dockerfile -t zsoo108/eatlog-backend:demo-100-v1 .
```

## 공개 이미지 갱신

저장소 루트에서 빌드한다. Dockerfile별 허용 목록을 유지하고 공개 가능한 코드와 정적 파일만 포함됐는지 확인한다.
아래 push는 개인 Docker Hub의 공개 latest 태그를 갱신한다.

```powershell
docker build -f deploy/personal/api.Dockerfile -t zsoo108/eatlog-backend:latest .
docker build -f deploy/personal/web.Dockerfile -t zsoo108/eatlog-frontend:latest .
docker push zsoo108/eatlog-backend:latest
docker push zsoo108/eatlog-frontend:latest
```
