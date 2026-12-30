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

## 소셜 로그인과 가상 매장

빈 DB에는 가상 매장 100곳을 자동 등록한다. 등록 기록은 `seed_state` 볼륨에 저장한다.

개인 Docker 배포의 A01·A02 로그인은 소셜 인증에 성공한 새 사용자를 고객으로 가입시킨다. 기존 사용자는 연결된 계정으로 로그인한다. 가상 인물 코드는 필요 없고 매장 권한은 별도로 확인한다. 기존 계정에 다른 로그인 수단을 추가하려면 로그인 후 마이페이지에서 연결한다.

각 제공자의 개발자 콘솔에 아래 복귀 주소를 등록한다.

- Google `http://localhost/auth/google/callback`
- 네이버 `http://localhost/auth/naver/callback`
- 카카오 `http://localhost/auth/kakao/callback`

AI 및 소셜 로그인 설정은 [통합 .env 예시](standalone.md)를 참고한다.
개인 .env를 변경한 뒤 `docker compose up -d`로 반영한다.
루트 개발 환경의 .env를 변경해도 개인 환경은 자동 갱신되지 않는다.

## 가상 매장 포함 이미지 빌드

저장소 루트에서 다음 명령을 실행한다. API를 변경하면 먼저 demo.Dockerfile의 기반 이미지 다이제스트를 갱신하고 새 태그를 두 Compose 파일에 반영한다.

```powershell
docker build -f deploy/personal/demo.Dockerfile -t zsoo108/eatlog-backend:demo-100-v2 .
```

## 공개 이미지 갱신

저장소 루트에서 빌드한다. Dockerfile별 허용 목록을 유지하고 공개 가능한 코드와 정적 파일만 포함됐는지 확인한다.
웹 이미지는 다음 명령으로 빌드한다. 두 이미지를 공개하기 전에 새 태그와 Compose 파일을 확인한다.

```powershell
docker build -f deploy/personal/web.Dockerfile -t zsoo108/eatlog-frontend:demo-100-v2 .
```

### A01·A02 검증 기록

- 웹 로그인 → `/auth/{provider}/start` → `/auth/{provider}/callback` → `/auth/me` 흐름에서 고객 계정과 세션을 확인한다.
- 격리 DB에서 세 공급자의 인증 응답을 모의로 대체해 첫 가입과 재로그인 시 같은 계정을 사용하는지, 매장 권한이 없는지, 잘못된 상태 값과 재사용한 요청이 거절되는지 확인했다.
- 관련 테이블은 `accounts`, `account_profiles`, `auth_identities`, `auth_oauth_flows`, `auth_sessions`, `store_staff`다. 실제 로그인에는 공급자별 앱 설정이 필요하다.
