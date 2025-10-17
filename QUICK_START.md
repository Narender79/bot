# 🚀 Quick Start Guide - Medical Diagnosis Telegram Bot

## 📋 What You Need to Transfer to a New System

### **Essential Files:**
```
ChatBot/
├── telegram_bot.py          # Main bot
├── medical_database.py      # Disease database  
├── image_analyzer.py        # Image analysis
├── config.py               # Configuration
├── requirements.txt        # Dependencies
├── deploy.py              # Cross-platform setup script
├── deploy.bat             # Windows setup script
├── deploy.sh              # Linux/macOS setup script
├── test_bot.py            # Testing script
└── README.md              # Documentation
```

## 🖥️ **Quick Setup on Any System**

### **Option 1: Automated Setup (Recommended)**
```bash
# Copy all files to new system, then run:
python deploy.py
```

### **Option 2: Manual Setup**

#### **Windows:**
```cmd
# Double-click deploy.bat
# OR run in Command Prompt:
deploy.bat
```

#### **Linux/macOS:**
```bash
# Make executable and run:
chmod +x deploy.sh
./deploy.sh
```

#### **Manual Commands:**
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create .env file with your bot token
echo "TELEGRAM_BOT_TOKEN=your_token_here" > .env

# 3. Test setup
python test_bot.py

# 4. Run bot
python telegram_bot.py
```

## 🔑 **What You Need:**

1. **Bot Token** - Get from [@BotFather](https://t.me/BotFather)
2. **Python 3.8+** - Download from [python.org](https://python.org)
3. **Internet Connection** - For Telegram API

## ✅ **Verification Steps:**

1. **Check Python:** `python --version` (should be 3.8+)
2. **Test Dependencies:** `python test_bot.py` (all tests should pass)
3. **Start Bot:** `python telegram_bot.py` (should show "Bot is starting...")

## 🚨 **Common Issues & Solutions:**

### **"Module not found" errors:**
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### **Permission errors (Linux/macOS):**
```bash
pip install --user -r requirements.txt
```

### **OpenCV issues:**
```bash
pip install opencv-python-headless
```

### **Bot token errors:**
- Check token is correct in .env file
- Ensure no extra spaces or quotes
- Verify bot is not running elsewhere

## 📱 **After Setup:**

1. **Find your bot** on Telegram (search for the username you created)
2. **Send `/start`** to begin
3. **Upload photos** for skin analysis
4. **Use commands** like `/diseases`, `/symptoms`, `/info`

## 🔧 **System-Specific Notes:**

### **Windows:**
- Use `python` command (not `python3`)
- Run Command Prompt as Administrator if needed
- Use `deploy.bat` for easiest setup

### **macOS:**
- May need `python3` instead of `python`
- Install Xcode command line tools if needed
- Use `deploy.sh` for automated setup

### **Linux:**
- Install `python3-pip` if pip not available
- May need `sudo` for system-wide installation
- Use `deploy.sh` for automated setup

## 🐳 **Docker Option (Advanced):**

If you want to use Docker on any system:

```bash
# Build image
docker build -t medical-bot .

# Run container
docker run -d --name medical-bot \
  -e TELEGRAM_BOT_TOKEN=your_token_here \
  medical-bot
```

## 📞 **Need Help?**

1. **Check logs** - Look for error messages in terminal
2. **Run tests** - `python test_bot.py` to verify setup
3. **Check .env** - Ensure bot token is correct
4. **Verify internet** - Bot needs connection to Telegram API

---

**🎉 That's it! Your medical diagnosis bot should be running on any system!**
