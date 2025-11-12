
@echo off
REM Inicia o servidor Python EducaNet (porta 5500)
cd /d %~dp0\server_py
python server.py 0.0.0.0 5500
pause
