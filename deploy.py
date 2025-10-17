#!/usr/bin/env python3
"""
Cross-platform deployment script for Medical Diagnosis Telegram Bot
Run this script on any new system to set up the bot
"""

import os
import sys
import subprocess
import platform

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def check_pip():
    """Check if pip is available"""
    try:
        import pip
        print("✅ pip is available")
        return True
    except ImportError:
        print("❌ pip not found. Installing...")
        try:
            subprocess.run([sys.executable, "-m", "ensurepip", "--upgrade"], check=True)
            print("✅ pip installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("❌ Failed to install pip")
            return False

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "pip"], check=True)
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def create_env_file():
    """Create .env file if it doesn't exist"""
    if os.path.exists('.env'):
        print("✅ .env file already exists")
        return True
    
    print("\n🔧 Creating .env file...")
    bot_token = input("Enter your Telegram bot token: ").strip()
    
    if not bot_token:
        print("❌ Bot token is required")
        return False
    
    env_content = f"""TELEGRAM_BOT_TOKEN={bot_token}
MEDICAL_AI_API_KEY=your_api_key_here
DATABASE_URL=sqlite:///medical_bot.db
LOG_LEVEL=INFO"""
    
    try:
        with open('.env', 'w', encoding='utf-8') as f:
            f.write(env_content)
        print("✅ .env file created successfully")
        return True
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return False

def test_installation():
    """Test if everything is working"""
    print("\n🧪 Testing installation...")
    try:
        result = subprocess.run([sys.executable, "test_bot.py"], 
                              capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            print("✅ All tests passed!")
            return True
        else:
            print("❌ Tests failed:")
            print(result.stdout)
            print(result.stderr)
            return False
    except subprocess.TimeoutExpired:
        print("❌ Test timed out")
        return False
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def show_system_info():
    """Show system information"""
    print("🖥️  System Information:")
    print(f"   Platform: {platform.system()} {platform.release()}")
    print(f"   Architecture: {platform.machine()}")
    print(f"   Python: {sys.version}")
    print(f"   Working Directory: {os.getcwd()}")

def main():
    """Main deployment function"""
    print("🏥 Medical Diagnosis Telegram Bot - Deployment Script")
    print("=" * 60)
    
    show_system_info()
    
    # Check prerequisites
    if not check_python_version():
        return False
    
    if not check_pip():
        return False
    
    # Install dependencies
    if not install_dependencies():
        return False
    
    # Create .env file
    if not create_env_file():
        return False
    
    # Test installation
    if not test_installation():
        print("\n⚠️  Installation completed but tests failed.")
        print("You can still try running the bot with: python telegram_bot.py")
        return False
    
    print("\n" + "=" * 60)
    print("🎉 Deployment completed successfully!")
    print("\n🚀 To start your bot, run:")
    print("   python telegram_bot.py")
    print("\n📱 To stop the bot, press Ctrl+C")
    print("\n📖 For more information, see README.md")
    
    # Ask if user wants to start the bot now
    start_now = input("\n🤖 Do you want to start the bot now? (y/n): ").strip().lower()
    if start_now in ['y', 'yes']:
        print("\n🚀 Starting bot...")
        try:
            subprocess.run([sys.executable, "telegram_bot.py"])
        except KeyboardInterrupt:
            print("\n🛑 Bot stopped by user")
        except Exception as e:
            print(f"\n❌ Error starting bot: {e}")
    
    return True

if __name__ == '__main__':
    try:
        success = main()
        if not success:
            print("\n❌ Deployment failed. Please check the errors above.")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n🛑 Deployment cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
