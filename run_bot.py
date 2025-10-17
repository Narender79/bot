#!/usr/bin/env python3
"""
Simple script to run the Medical Diagnosis Telegram Bot
"""

import sys
import os

def main():
    """Run the medical bot"""
    print("🏥 Starting Medical Diagnosis Telegram Bot...")
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("❌ .env file not found!")
        print("📝 Please run 'python setup.py' first to create the configuration file.")
        return
    
    # Import and run the bot
    try:
        from telegram_bot import main as run_bot
        run_bot()
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("📦 Please install requirements: pip install -r requirements.txt")
    except Exception as e:
        print(f"❌ Error starting bot: {e}")

if __name__ == '__main__':
    main()
