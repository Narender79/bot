# 🚀 Medical Diagnosis Bot - Windows 10 Setup Guide

## 📋 **Fresh Windows 10 System Setup**

This guide is specifically for setting up the Medical Diagnosis Telegram Bot on a **fresh Windows 10 system** with nothing installed.

## 🔗 **Step 1: Clone from GitHub**

### **Option A: Using Git (Recommended)**
```cmd
# First, install Git for Windows
# Download from: https://git-scm.com/download/win
# Install with default settings

# Open Command Prompt (Win + R, type "cmd", press Enter)
# Clone the repository
git clone https://github.com/yourusername/bot.git
cd medical-bot
```

### **Option B: Download ZIP (If Git not available)**
```cmd
# Go to your GitHub repository
# Click "Code" → "Download ZIP"
# Extract the ZIP file to C:\medical-bot\
# Open Command Prompt and navigate to the folder
cd C:\medical-bot
```

## 🐍 **Step 2: Install Python**

### **Download and Install Python:**
1. **Go to:** https://www.python.org/downloads/
2. **Download:** Python 3.8 or higher (latest version recommended)
3. **Important:** ✅ **CHECK "Add Python to PATH"** during installation
4. **Install:** Run the installer as Administrator
5. **Restart:** Command Prompt after installation

### **Verify Python Installation:**
```cmd
# Open NEW Command Prompt (Win + R, type "cmd", press Enter)
python --version
# Should show: Python 3.x.x

# Also check pip
pip --version
# Should show: pip x.x.x
```

**If Python not found:**
- Restart Command Prompt
- Or restart your computer
- Or manually add Python to PATH

## 📦 **Step 3: Install Dependencies**

```cmd
# Navigate to your project folder
cd C:\medical-bot

# Upgrade pip to latest version
python -m pip install --upgrade pip

# Install all required packages
pip install -r requirements.txt
```

**Expected Output:**
```
Successfully installed python-telegram-bot-22.5 opencv-python-4.12.0.88 numpy-2.2.6 Pillow-12.0.0 python-dotenv-1.1.1
```

## 🔑 **Step 4: Configure Bot Token**

### **Create .env file:**
```cmd
# Create .env file with your bot token
echo TELEGRAM_BOT_TOKEN=7349880274:AAGu96Kss4EKJmY1YWWkp6eBUGrCQxWm0GM > .env
echo MEDICAL_AI_API_KEY=your_api_key_here >> .env
echo DATABASE_URL=sqlite:///medical_bot.db >> .env
echo LOG_LEVEL=INFO >> .env
```

### **Or manually create .env file:**
1. **Open Notepad**
2. **Type this content:**
```
TELEGRAM_BOT_TOKEN=7349880274:AAGu96Kss4EKJmY1YWWkp6eBUGrCQxWm0GM
MEDICAL_AI_API_KEY=your_api_key_here
DATABASE_URL=sqlite:///medical_bot.db
LOG_LEVEL=INFO
```
3. **Save as:** `.env` (make sure to select "All Files" in save dialog)
4. **Save in:** Your project folder (same folder as telegram_bot.py)

## 🧪 **Step 5: Test Installation**

```cmd
# Run the test script
python test_bot.py
```

**Expected Output:**
```
🏥 Medical Diagnosis Bot - Setup Test
==================================================

📋 Running Import Test...
✅ All dependencies are working correctly!

📋 Running Configuration Test...
✅ Bot token found in .env file

📋 Running Medical Database Test...
✅ Medical database loaded with 8 diseases

📋 Running Image Analyzer Test...
✅ Image analyzer ready for processing

🎉 All tests passed! Your bot is ready to run.
```

## 🚀 **Step 6: Start the Bot**

```cmd
# Start the medical diagnosis bot
python telegram_bot.py
```

**Expected Output:**
```
🤖 Medical Diagnosis Bot is starting...
Press Ctrl+C to stop the bot
2025-10-17 19:36:56,659 - httpx - INFO - HTTP Request: POST https://api.telegram.org/bot7349880274:AAGu96Kss4EKJmY1YWWkp6eBUGrCQxWm0GM/getMe "HTTP/1.1 200 OK"
2025-10-17 19:36:56,920 - httpx - INFO - HTTP Request: POST https://api.telegram.org/bot7349880274:AAGu96Kss4EKJmY1YWWkp6eBUGrCQxWm0GM/deleteWebhook "HTTP/1.1 200 OK"
2025-10-17 19:36:56,924 - telegram.ext.Application - INFO - Application started
```

## 📱 **Step 7: Test Your Bot**

1. **Open Telegram** on your phone or computer
2. **Search for your bot** using the username you created with @BotFather
3. **Send `/start`** to begin
4. **Upload a photo** to test image analysis

## 🛠️ **Troubleshooting Common Issues**

### **"Python is not recognized" Error:**
```cmd
# Solution: Reinstall Python with "Add to PATH" checked
# Or manually add Python to PATH:
# 1. Right-click "This PC" → Properties → Advanced System Settings
# 2. Environment Variables → System Variables → Path → Edit
# 3. Add: C:\Users\YourName\AppData\Local\Programs\Python\Python3x\
# 4. Add: C:\Users\YourName\AppData\Local\Programs\Python\Python3x\Scripts\
```

### **"pip is not recognized" Error:**
```cmd
# Solution: Use python -m pip instead
python -m pip install -r requirements.txt
```

### **"Module not found" Errors:**
```cmd
# Solution: Reinstall dependencies
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### **OpenCV Installation Issues:**
```cmd
# If opencv-python fails, try:
pip install opencv-python-headless
```

### **Permission Errors:**
```cmd
# Run Command Prompt as Administrator
# Right-click Command Prompt → "Run as administrator"
```

## 🔧 **Quick Commands Summary**

```cmd
# 1. Clone repository
git clone https://github.com/yourusername/medical-bot.git
cd medical-bot

# 2. Install Python (from python.org with "Add to PATH")

# 3. Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt

# 4. Create .env file
echo TELEGRAM_BOT_TOKEN=7349880274:AAGu96Kss4EKJmY1YWWkp6eBUGrCQxWm0GM > .env

# 5. Test setup
python test_bot.py

# 6. Start bot
python telegram_bot.py
```

## 📱 **Bot Management**

### **Stop Bot:**
- Press `Ctrl+C` in Command Prompt

### **Restart Bot:**
```cmd
python telegram_bot.py
```

### **Check if Bot is Running:**
- Look for "Application started" message in Command Prompt
- Check Telegram for bot responses

## 🎯 **What Your Bot Can Do**

- **Analyze skin images** using AI
- **Detect 8+ skin conditions** (acne, eczema, psoriasis, etc.)
- **Provide treatment recommendations**
- **List medications and dosages**
- **Search diseases by symptoms**

## ⚠️ **Important Notes**

- **Keep Command Prompt open** while bot is running
- **Don't close the window** or bot will stop
- **Internet connection required** for Telegram API
- **Bot token is already configured** in this guide

---

## 🎉 **You're All Set!**

Your Medical Diagnosis Telegram Bot is now running on Windows 10! 

**Next Steps:**
1. Test the bot on Telegram
2. Upload photos for analysis
3. Try different commands like `/diseases`, `/symptoms`

**Need Help?** Check the troubleshooting section above or run `python test_bot.py` to verify everything is working.
