@echo off
echo 🚀 Setting up Ultimate Video Processor...
echo.

REM Create virtual environment
python -m venv video_processor_env
echo ✅ Virtual environment created

REM Activate and install packages
call video_processor_env\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt

echo.
echo 🎉 Setup completed!
echo.
echo 📝 TO RUN THE APPLICATION:
echo   1. video_processor_env\Scripts\activate
echo   2. python main.py
echo.
pause