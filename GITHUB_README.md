# 🏥 Medical Diagnosis Telegram Bot

A sophisticated Telegram chatbot that analyzes patient images to detect skin conditions and provides medical information, treatment recommendations, and medication suggestions.

## 🚀 Quick Start (Windows 10)

### **Prerequisites:**
- Windows 10
- Internet connection
- Telegram account

### **Setup Steps:**

1. **Clone this repository:**
   ```cmd
   git clone https://github.com/yourusername/medical-bot.git
   cd medical-bot
   ```

2. **Install Python:**
   - Download from: https://www.python.org/downloads/
   - ✅ **IMPORTANT:** Check "Add Python to PATH" during installation

3. **Run setup script:**
   ```cmd
   setup_windows.bat
   ```

4. **Start the bot:**
   ```cmd
   python telegram_bot.py
   ```

## 📱 How to Use

1. **Find your bot** on Telegram (search for the username you created with @BotFather)
2. **Send `/start`** to begin
3. **Upload photos** of skin conditions for analysis
4. **Get medical information** and treatment recommendations

## 🤖 Bot Commands

- `/start` - Welcome message and main menu
- `/help` - Detailed help and instructions
- `/analyze` - Instructions for image analysis
- `/diseases` - List all available diseases
- `/symptoms <symptom1, symptom2>` - Search diseases by symptoms
- `/info <disease_name>` - Get detailed disease information

## 🔬 Supported Skin Conditions

- **Acne** - Pimples, blackheads, whiteheads
- **Eczema** - Dry, itchy, inflamed skin
- **Psoriasis** - Thick red patches with silvery scales
- **Rosacea** - Facial redness and visible blood vessels
- **Vitiligo** - White patches due to pigment loss
- **Melasma** - Brown patches on the face
- **Contact Dermatitis** - Skin reaction to irritants/allergens
- **Seborrheic Dermatitis** - Scaly patches and dandruff

## 🛠️ Manual Setup (If batch file doesn't work)

```cmd
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create .env file
echo TELEGRAM_BOT_TOKEN=your_bot_token_here > .env

# 3. Test setup
python test_bot.py

# 4. Start bot
python telegram_bot.py
```

## ⚠️ Important Disclaimers

- **For Educational Purposes Only** - This bot is designed for informational purposes
- **Not a Replacement for Medical Care** - Always consult healthcare professionals
- **Preliminary Analysis** - Results should be verified by medical experts
- **Privacy** - Images are processed locally and not stored permanently

## 🔧 Troubleshooting

### **"Python is not recognized"**
- Reinstall Python with "Add to PATH" checked
- Restart Command Prompt

### **"Module not found" errors**
```cmd
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### **Bot not responding**
- Check if bot token is correct in .env file
- Ensure internet connection
- Verify bot is not running elsewhere

## 📁 Project Structure

```
medical-bot/
├── telegram_bot.py          # Main bot handler
├── medical_database.py      # Disease database
├── image_analyzer.py        # Image analysis engine
├── config.py               # Configuration management
├── requirements.txt        # Python dependencies
├── setup_windows.bat       # Windows setup script
├── WINDOWS_SETUP.md        # Detailed Windows setup guide
└── test_bot.py            # Testing script
```

## 🎯 Features

- **AI-Powered Image Analysis** - Computer vision for skin condition detection
- **Comprehensive Medical Database** - 8+ skin conditions with detailed information
- **Treatment Recommendations** - Specific treatments and medications
- **Interactive Interface** - User-friendly Telegram interface
- **Symptom Search** - Find diseases based on symptoms
- **Confidence Scoring** - Reliability indicators for diagnoses

## 📞 Support

If you encounter any issues:

1. **Check the logs** in Command Prompt
2. **Run the test script:** `python test_bot.py`
3. **Verify your .env file** has the correct bot token
4. **Ensure internet connection** for Telegram API

## 📄 License

This project is for educational and informational purposes. Please ensure compliance with medical regulations in your jurisdiction.

---

**🎉 Ready to start diagnosing skin conditions with AI!**
