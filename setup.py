"""
Setup script for Medical Diagnosis Telegram Bot
"""

import os
import sys

def create_env_file():
    """Create .env file from template"""
    if not os.path.exists('.env'):
        if os.path.exists('env_example.txt'):
            with open('env_example.txt', 'r') as template:
                content = template.read()
            
            with open('.env', 'w') as env_file:
                env_file.write(content)
            
            print("✅ Created .env file from template")
            print("📝 Please edit .env file and add your Telegram bot token")
        else:
            print("❌ env_example.txt not found")
    else:
        print("ℹ️  .env file already exists")

def check_requirements():
    """Check if all required packages are installed"""
    try:
        import telegram
        import cv2
        import numpy
        import PIL
        import requests
        import dotenv
        print("✅ All required packages are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        print("📦 Please install requirements: pip install -r requirements.txt")
        return False

def main():
    """Main setup function"""
    print("🏥 Medical Diagnosis Telegram Bot Setup")
    print("=" * 40)
    
    # Create .env file
    create_env_file()
    
    # Check requirements
    if not check_requirements():
        return
    
    # Check bot token
    from dotenv import load_dotenv
    load_dotenv()
    
    bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
    if not bot_token or bot_token == 'your_bot_token_here':
        print("\n⚠️  Bot token not configured!")
        print("1. Get a bot token from @BotFather on Telegram")
        print("2. Edit .env file and add your token")
        print("3. Run this setup again")
        return
    
    print("✅ Bot token is configured")
    print("\n🚀 Setup complete! You can now run the bot with:")
    print("   python telegram_bot.py")

if __name__ == '__main__':
    main()
