@echo off
cd /d "%~dp0"
start "Painel" /min python server.py
timeout /t 2 >nul
rem Ajuste 1920,0 para a posicao do seu segundo monitor (se ele fica a esquerda, use -1920,0)
start "" chrome --kiosk --new-window --user-data-dir="%TEMP%\painel-hw" --window-position=1920,0 http://localhost:8000
