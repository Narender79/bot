#!/bin/bash

echo "🏥 Medical Diagnosis Telegram Bot - Linux/macOS Deployment"
echo "=========================================================="

# Check if Python is installed
echo ""
echo "📋 Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 not found. Please install Python 3.8+"
    exit 1
fi

python3 --version
echo "✅ Python3 found"

# Check if pip is installed
echo ""
echo "📦 Checking pip installation..."
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 not found. Installing..."
    python3 -m ensurepip --upgrade
fi

echo "✅ pip3 found"

# Install dependencies
echo ""
echo "📦 Installing dependencies..."
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✅ Dependencies installed successfully"

# Create .env file
echo ""
echo "🔧 Setting up configuration..."
if [ ! -f .env ]; then
    read -p "Enter your Telegram bot token: " BOT_TOKEN
    cat > .env << EOF
TELEGRAM_BOT_TOKEN=$BOT_TOKEN
MEDICAL_AI_API_KEY=your_api_key_here
DATABASE_URL=sqlite:///medical_bot.db
LOG_LEVEL=INFO
EOF
    echo "✅ .env file created"
else
    echo "✅ .env file already exists"
fi

# Test installation
echo ""
echo "🧪 Testing installation..."
python3 test_bot.py

if [ $? -ne 0 ]; then
    echo "⚠️  Tests failed, but you can still try running the bot"
fi

echo ""
echo "🎉 Setup complete!"
echo ""
echo "🚀 To start your bot, run:"
echo "   python3 telegram_bot.py"
echo ""
echo "📱 To stop the bot, press Ctrl+C"
echo ""

read -p "🤖 Do you want to start the bot now? (y/n): " START_NOW
if [[ $START_NOW =~ ^[Yy]$ ]]; then
    echo ""
    echo "🚀 Starting bot..."
    python3 telegram_bot.py
fi
