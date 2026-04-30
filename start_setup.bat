@echo off
REM Create venv and install requirements
python -m venv .venv
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.
echo Setup complete. Please copy .env.example to .env and fill in keys.
pause