
@echo off
REM Treina o modelo de IA (instale dependencias primeiro)
python -m pip install -r requirements.txt
python ai_grade.py --train train_sample.csv
pause
