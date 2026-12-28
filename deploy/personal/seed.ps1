param([switch]$SignupOnly)
$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    $identity = docker compose exec -T db psql -U eatlog -Atc 'SELECT system_identifier FROM pg_control_system()'
    if ($LASTEXITCODE -ne 0 -or $identity -notmatch '^[0-9]+$') { throw 'Personal DB unavailable' }
    $scripts = (Resolve-Path ../../scripts).Path
    $state = (New-Item -ItemType Directory -Force -Path .private).FullName
    if ($SignupOnly) {
        docker compose run --rm --no-deps -T -e "PERSONAL_DB_ID=$identity" `
            -v "${state}:/app/.private" -v "${PSScriptRoot}/signup.py:/app/signup.py:ro" api python /app/signup.py
        if ($LASTEXITCODE -ne 0) { throw 'Personal signup setup failed' }
        return
    }
    docker compose run --rm --no-deps -T -e "PERSONAL_DB_ID=$identity" `
        -v "${scripts}:/app/scripts:ro" -v "${state}:/app/.private" `
        -v "${PSScriptRoot}/seed.py:/app/seed.py:ro" api python /app/seed.py
    if ($LASTEXITCODE -ne 0) { throw 'Personal seed failed' }
} finally {
    Pop-Location
}
