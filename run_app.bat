@echo off
if not exist ".venv\Scripts\activate.bat" (
    echo Virtual env not found. Run start_setup.bat first.
    pause
    exit /b
)
call .venv\Scripts\activate
REM Load .env file
for /f "usebackq delims=" %%a in (".env") do set "%%a"
python app.py
pause