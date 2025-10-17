@echo off
title Medical Diagnosis Bot - Windows Setup
color 0A

echo.
echo ========================================
echo  🏥 Medical Diagnosis Bot Setup
echo  Windows 10 Fresh System Setup
echo ========================================
echo.

echo 📋 Checking if Python is installed...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found!
    echo.
    echo 📥 Please install Python first:
    echo    1. Go to: https://www.python.org/downloads/
    echo    2. Download Python 3.8 or higher
    echo    3. IMPORTANT: Check "Add Python to PATH" during installation
    echo    4. Restart Command Prompt after installation
    echo    5. Run this script again
    echo.
    pause
    exit /b 1
)

echo ✅ Python found!
python --version

echo.
echo 📦 Installing/upgrading pip...
python -m pip install --upgrade pip

echo.
echo 📦 Installing required packages...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ❌ Failed to install dependencies
    echo 💡 Try running Command Prompt as Administrator
    pause
    exit /b 1
)

echo.
echo 🔧 Creating .env file...
if not exist .env (
    echo TELEGRAM_BOT_TOKEN=7349880274:AAGu96Kss4EKJmY1YWWkp6eBUGrCQxWm0GM > .env
    echo MEDICAL_AI_API_KEY=your_api_key_here >> .env
    echo DATABASE_URL=sqlite:///medical_bot.db >> .env
    echo LOG_LEVEL=INFO >> .env
    echo ✅ .env file created
) else (
    echo ✅ .env file already exists
)

echo.
echo 🧪 Testing installation...
python test_bot.py
if %errorlevel% neq 0 (
    echo ⚠️  Tests failed, but you can still try running the bot
    echo.
) else (
    echo ✅ All tests passed!
    echo.
)

echo ========================================
echo  🎉 Setup Complete!
echo ========================================
echo.
echo 🚀 To start your bot, run:
echo    python telegram_bot.py
echo.
echo 📱 To stop the bot, press Ctrl+C
echo.

set /p START_NOW="🤖 Do you want to start the bot now? (y/n): "
if /i "%START_NOW%"=="y" (
    echo.
    echo 🚀 Starting Medical Diagnosis Bot...
    echo 📱 Open Telegram and search for your bot
    echo.
    python telegram_bot.py
) else (
    echo.
    echo 📖 Setup complete! Run 'python telegram_bot.py' when ready.
)

echo.
pause
