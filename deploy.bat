@echo off
echo 🏥 Medical Diagnosis Telegram Bot - Windows Deployment
echo =====================================================

echo.
echo 📋 Checking Python installation...
python --version
if %errorlevel% neq 0 (
    echo ❌ Python not found. Please install Python 3.8+ from python.org
    pause
    exit /b 1
)

echo.
echo 📦 Installing dependencies...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo 🔧 Setting up configuration...
if not exist .env (
    set /p BOT_TOKEN="Enter your Telegram bot token: "
    echo TELEGRAM_BOT_TOKEN=%BOT_TOKEN% > .env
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
)

echo.
echo 🎉 Setup complete!
echo.
echo 🚀 To start your bot, run:
echo    python telegram_bot.py
echo.
echo 📱 To stop the bot, press Ctrl+C
echo.

set /p START_NOW="🤖 Do you want to start the bot now? (y/n): "
if /i "%START_NOW%"=="y" (
    echo.
    echo 🚀 Starting bot...
    python telegram_bot.py
)

pause
