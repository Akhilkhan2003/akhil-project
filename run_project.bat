@echo off
echo ------------------------------------------------
echo      DEEPGUARD VISION - QUICK START 
echo ------------------------------------------------

:: 1. Create Virtual Environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

:: 2. Activate Virtual Environment
echo Activating virtual environment...
call venv\Scripts\activate

:: 3. Install Minimal Dependencies
echo Installing lightweight requirements (Flask, Pillow)...
pip install flask pillow --quiet

:: 4. Start the Application
echo Starting the Lite Mode Project...
echo ------------------------------------------------
echo Visit: http://127.0.0.1:5000 in your browser.
echo ------------------------------------------------
python app_lite.py

pause
