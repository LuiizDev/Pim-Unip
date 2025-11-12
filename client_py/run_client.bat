
@echo off
REM Executa o cliente. Uso: run_client.bat 127.0.0.1
set HOST=%1
if "%HOST%"=="" set HOST=127.0.0.1
cd /d %~dp0
python client.py --host %HOST% --port 5500
pause
