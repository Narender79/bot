# 🏥 Medical Diagnosis Telegram Bot

A sophisticated Telegram chatbot that can analyze patient images to detect skin conditions and provide medical information, treatment recommendations, and medication suggestions.

## ✨ Features

- **Image Analysis**: Upload photos of skin conditions for AI-powered analysis
- **Disease Detection**: Identifies common skin conditions like acne, eczema, psoriasis, rosacea, etc.
- **Medical Database**: Comprehensive database with symptoms, treatments, and medications
- **Treatment Recommendations**: Provides detailed treatment plans and medication suggestions
- **Interactive Interface**: User-friendly Telegram interface with inline keyboards
- **Symptom Search**: Search for diseases based on symptoms
- **Detailed Information**: Get comprehensive information about specific diseases

## 🔧 Supported Skin Conditions

- **Acne** - Pimples, blackheads, whiteheads
- **Eczema** - Dry, itchy, inflamed skin
- **Psoriasis** - Thick red patches with silvery scales
- **Rosacea** - Facial redness and visible blood vessels
- **Vitiligo** - White patches due to pigment loss
- **Melasma** - Brown patches on the face
- **Contact Dermatitis** - Skin reaction to irritants/allergens
- **Seborrheic Dermatitis** - Scaly patches and dandruff

## 🚀 Quick Start

### 1. Prerequisites

- Python 3.8 or higher
- Telegram account
- Bot token from [@BotFather](https://t.me/BotFather)

### 2. Installation

```bash
# Clone or download the project
cd ChatBot

# Install dependencies
pip install -r requirements.txt

# Run setup
python setup.py
```

### 3. Configuration

1. **Get Bot Token**:
   - Message [@BotFather](https://t.me/BotFather) on Telegram
   - Create a new bot with `/newbot`
   - Copy the bot token

2. **Configure Environment**:
   - Edit the `.env` file
   - Add your bot token:
   ```
   TELEGRAM_BOT_TOKEN=your_actual_bot_token_here
   ```

### 4. Run the Bot

```bash
python telegram_bot.py
```

## 📱 How to Use

### Bot Commands

- `/start` - Welcome message and main menu
- `/help` - Detailed help and instructions
- `/analyze` - Instructions for image analysis
- `/diseases` - List all available diseases
- `/symptoms <symptom1, symptom2>` - Search diseases by symptoms
- `/info <disease_name>` - Get detailed disease information

### Image Analysis

1. **Take a clear photo** of the affected skin area
2. **Ensure good lighting** - natural light works best
3. **Send the photo** to the bot
4. **Wait for analysis** - the bot will process and provide results
5. **Review results** - get diagnosis, treatments, and medications

### Example Usage

```
User: /start
Bot: Welcome to Medical Diagnosis Bot! [Shows menu]

User: [Sends photo of skin condition]
Bot: 🔍 Analyzing image... This may take a few moments.
Bot: [Provides detailed analysis with diagnosis, treatments, medications]

User: /symptoms redness, itching, scaling
Bot: [Shows matching diseases with confidence scores]

User: /info eczema
Bot: [Provides comprehensive information about eczema]
```

## 🏗️ Project Structure

```
ChatBot/
├── telegram_bot.py          # Main bot handler
├── medical_database.py      # Disease database and medical information
├── image_analyzer.py        # Image analysis and AI processing
├── config.py               # Configuration management
├── setup.py                # Setup and installation script
├── requirements.txt        # Python dependencies
├── env_example.txt         # Environment variables template
└── README.md              # This file
```

## 🔬 How It Works

### Image Analysis Process

1. **Image Processing**: Converts uploaded images to OpenCV format
2. **Color Analysis**: Detects redness, dark spots, discoloration
3. **Texture Analysis**: Analyzes skin texture (smooth, rough, scaly)
4. **Shape Analysis**: Identifies patterns (circular, linear, irregular)
5. **Condition Detection**: Matches patterns to known skin conditions
6. **Confidence Scoring**: Provides confidence levels for diagnoses

### Medical Database

- **Comprehensive Information**: Symptoms, descriptions, treatments, medications
- **Symptom Matching**: Advanced search algorithm for symptom-based diagnosis
- **Treatment Plans**: Detailed treatment recommendations
- **Medication Lists**: Specific medications with dosages and usage

## ⚠️ Important Disclaimers

- **For Educational Purposes Only**: This bot is designed for informational purposes
- **Not a Replacement for Medical Care**: Always consult healthcare professionals
- **Preliminary Analysis**: Results should be verified by medical experts
- **Privacy**: Images are processed locally and not stored permanently

## 🛠️ Technical Details

### Dependencies

- `python-telegram-bot` - Telegram Bot API wrapper
- `opencv-python` - Computer vision and image processing
- `Pillow` - Image manipulation
- `numpy` - Numerical computing
- `python-dotenv` - Environment variable management

### AI/ML Components

- **Computer Vision**: OpenCV for image processing
- **Pattern Recognition**: Custom algorithms for skin condition detection
- **Color Analysis**: HSV color space analysis for skin abnormalities
- **Texture Analysis**: Laplacian variance for texture classification

## 🔧 Customization

### Adding New Diseases

Edit `medical_database.py` to add new diseases:

```python
"new_disease": {
    "name": "New Disease",
    "symptoms": ["symptom1", "symptom2"],
    "description": "Disease description",
    "treatments": ["treatment1", "treatment2"],
    "medications": ["medication1", "medication2"],
    "severity": "mild_to_moderate"
}
```

### Modifying Analysis Parameters

Edit `image_analyzer.py` to adjust:
- Color detection thresholds
- Texture analysis parameters
- Shape recognition criteria
- Confidence scoring algorithms

## 🐛 Troubleshooting

### Common Issues

1. **Bot not responding**:
   - Check if bot token is correct
   - Ensure bot is running without errors
   - Verify internet connection

2. **Image analysis fails**:
   - Ensure image is clear and well-lit
   - Check image format (JPG, PNG supported)
   - Try with a different image

3. **Import errors**:
   - Run `pip install -r requirements.txt`
   - Check Python version (3.8+ required)

### Getting Help

- Check the logs for error messages
- Ensure all dependencies are installed
- Verify configuration settings
- Test with simple commands first

## 📄 License

This project is for educational and informational purposes. Please ensure compliance with medical regulations in your jurisdiction.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for:
- New disease additions
- Improved analysis algorithms
- UI/UX enhancements
- Bug fixes

---

**Remember**: This bot provides preliminary analysis only. Always consult healthcare professionals for proper medical diagnosis and treatment.
