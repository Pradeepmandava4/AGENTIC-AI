@echo off
echo 🎓 Agentic AI Curriculum Designer
echo ================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://python.org
    pause
    exit /b 1
)

echo ✅ Python is installed

REM Check if requirements are installed
python -c "import streamlit, langchain, crewai, openai" >nul 2>&1
if errorlevel 1 (
    echo ❌ Required packages are not installed
    echo Installing requirements...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Failed to install requirements
        pause
        exit /b 1
    )
)

echo ✅ Required packages are installed

REM Check for API key
if "%OPENAI_API_KEY%"=="" (
    echo ❌ OPENAI_API_KEY environment variable not set
    echo Please set your OpenAI API key:
    echo   set OPENAI_API_KEY=your_api_key_here
    echo.
    echo Then run this script again.
    pause
    exit /b 1
)

echo ✅ OpenAI API key is configured

REM Create directories
if not exist "data" mkdir data
if not exist "output" mkdir output
if not exist "templates" mkdir templates

echo ✅ Directory structure verified
echo.
echo 🚀 Starting the application...
echo The web interface will open in your browser at http://localhost:8501
echo Press Ctrl+C to stop the application
echo.

REM Start the application
python -m streamlit run main.py

pause



