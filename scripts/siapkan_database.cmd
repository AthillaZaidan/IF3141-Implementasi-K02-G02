@echo off
setlocal

cd /d "%~dp0\.."
for /f "usebackq tokens=1,* delims==" %%a in (".env") do set "%%a=%%b"

set "DB=%~1"
if "%DB%"=="" set "DB=%ODOO_DB_NAME%"
if "%DB%"=="" set "DB=odoo_app"
set "ODOO_DB_NAME=%DB%"

docker compose up -d db || exit /b 1
docker compose stop web || exit /b 1
docker compose exec -T db psql -U %POSTGRES_USER% -d postgres -c "DROP DATABASE IF EXISTS \"%DB%\" WITH (FORCE)" || exit /b 1
docker compose run --rm web odoo -d %DB% --load-language=id_ID -i warung_operasional --stop-after-init --without-demo=all || exit /b 1
docker compose up -d web || exit /b 1
echo Database %DB% siap di http://localhost:8069
