"""
Telegram Medical Bot - Main bot handler
Handles user interactions, image processing, and medical consultations
"""

import logging
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes
from telegram.constants import ParseMode
import config
from medical_database import MedicalDatabase
from image_analyzer import ImageAnalyzer

# Set up logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=getattr(logging, config.LOG_LEVEL)
)
logger = logging.getLogger(__name__)

class MedicalTelegramBot:
    def __init__(self):
        self.medical_db = MedicalDatabase()
        self.image_analyzer = ImageAnalyzer()
        self.user_sessions = {}  # Store user session data
    
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /start command"""
        welcome_message = """
🏥 **Welcome to Medical Diagnosis Bot!**

I can help you analyze skin conditions from images and provide medical information.

**Available Commands:**
/start - Show this welcome message
/help - Get help and instructions
/analyze - Analyze an image for skin conditions
/diseases - List available diseases
/symptoms - Search diseases by symptoms
/info <disease> - Get detailed information about a disease

**How to use:**
1. Send me a clear photo of the affected skin area
2. I'll analyze it and provide potential diagnoses
3. Get treatment recommendations and medication information

⚠️ **Important Disclaimer:**
This bot is for informational purposes only and should not replace professional medical advice. Always consult a healthcare professional for proper diagnosis and treatment.

Send me a photo to get started! 📸
        """
        
        keyboard = [
            [InlineKeyboardButton("📸 Analyze Image", callback_data="analyze_image")],
            [InlineKeyboardButton("📋 List Diseases", callback_data="list_diseases")],
            [InlineKeyboardButton("🔍 Search Symptoms", callback_data="search_symptoms")],
            [InlineKeyboardButton("❓ Help", callback_data="help")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            welcome_message,
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=reply_markup
        )
    
    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /help command"""
        help_message = """
🆘 **Help & Instructions**

**How to analyze an image:**
1. Take a clear, well-lit photo of the affected skin area
2. Send the photo to this bot
3. Wait for analysis results
4. Review the diagnosis and treatment recommendations

**Available Commands:**
• `/start` - Welcome message and main menu
• `/help` - This help message
• `/analyze` - Instructions for image analysis
• `/diseases` - List all available diseases
• `/symptoms <symptom1, symptom2>` - Search by symptoms
• `/info <disease_name>` - Get detailed disease information

**Tips for better results:**
• Use good lighting
• Take photos from multiple angles if needed
• Ensure the affected area is clearly visible
• Avoid blurry or dark images

**Supported skin conditions:**
• Acne
• Eczema
• Psoriasis
• Rosacea
• Vitiligo
• Melasma
• Contact Dermatitis
• Seborrheic Dermatitis

**Remember:** This bot provides preliminary analysis only. Always consult a healthcare professional for proper medical advice.
        """
        
        await update.message.reply_text(help_message, parse_mode=ParseMode.MARKDOWN)
    
    async def analyze_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /analyze command"""
        analyze_message = """
📸 **Image Analysis Instructions**

To analyze a skin condition:

1. **Take a clear photo** of the affected area
2. **Ensure good lighting** - natural light is best
3. **Focus on the problem area** - make it the main subject
4. **Send the photo** to this bot
5. **Wait for analysis** - I'll process the image and provide results

**What I can detect:**
• Color changes (redness, dark spots, discoloration)
• Texture abnormalities (roughness, scaling, smoothness)
• Shape patterns (circular, linear, irregular)
• Overall skin condition

**After analysis, you'll receive:**
• Potential diagnosis with confidence level
• Detailed symptoms and description
• Treatment recommendations
• Medication suggestions
• Severity assessment

Send me a photo now to get started! 📷
        """
        
        await update.message.reply_text(analyze_message, parse_mode=ParseMode.MARKDOWN)
    
    async def diseases_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /diseases command"""
        diseases = self.medical_db.get_all_diseases()
        
        diseases_message = "🏥 **Available Diseases:**\n\n"
        for i, disease in enumerate(diseases, 1):
            disease_info = self.medical_db.get_disease_info(disease)
            diseases_message += f"{i}. **{disease_info['name']}**\n"
            diseases_message += f"   Symptoms: {', '.join(disease_info['symptoms'][:3])}...\n\n"
        
        diseases_message += "Use `/info <disease_name>` to get detailed information about any disease."
        
        # Create inline keyboard for quick access
        keyboard = []
        for disease in diseases[:6]:  # Show first 6 diseases
            disease_info = self.medical_db.get_disease_info(disease)
            keyboard.append([InlineKeyboardButton(
                f"📋 {disease_info['name']}", 
                callback_data=f"info_{disease}"
            )])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            diseases_message,
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=reply_markup
        )
    
    async def symptoms_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /symptoms command"""
        if not context.args:
            await update.message.reply_text(
                "Please provide symptoms separated by commas.\n"
                "Example: `/symptoms redness, itching, scaling`",
                parse_mode=ParseMode.MARKDOWN
            )
            return
        
        symptoms = [s.strip() for s in ' '.join(context.args).split(',')]
        matching_diseases = self.medical_db.search_diseases_by_symptoms(symptoms)
        
        if not matching_diseases:
            await update.message.reply_text(
                "No diseases found matching those symptoms. "
                "Try different symptom descriptions or use `/diseases` to see available conditions."
            )
            return
        
        response = f"🔍 **Search Results for:** {', '.join(symptoms)}\n\n"
        
        for i, match in enumerate(matching_diseases[:5], 1):  # Show top 5 matches
            disease_info = match['info']
            confidence = match['match_score'] * 100
            response += f"{i}. **{disease_info['name']}** (Match: {confidence:.1f}%)\n"
            response += f"   {disease_info['description'][:100]}...\n\n"
        
        # Create inline keyboard for detailed info
        keyboard = []
        for match in matching_diseases[:3]:
            disease_key = match['disease']
            disease_info = match['info']
            keyboard.append([InlineKeyboardButton(
                f"📋 {disease_info['name']}", 
                callback_data=f"info_{disease_key}"
            )])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            response,
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=reply_markup
        )
    
    async def info_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /info command"""
        if not context.args:
            await update.message.reply_text(
                "Please specify a disease name.\n"
                "Example: `/info acne` or use `/diseases` to see available options."
            )
            return
        
        disease_name = ' '.join(context.args).lower()
        disease_info = self.medical_db.get_disease_info(disease_name)
        
        if not disease_info:
            # Try to find similar disease names
            all_diseases = self.medical_db.get_all_diseases()
            similar = [d for d in all_diseases if disease_name in d or any(disease_name in s for s in self.medical_db.get_disease_info(d)['symptoms'])]
            
            if similar:
                response = f"Disease '{disease_name}' not found. Did you mean:\n"
                for disease in similar[:3]:
                    disease_info = self.medical_db.get_disease_info(disease)
                    response += f"• {disease_info['name']}\n"
                response += f"\nUse `/info {similar[0]}` for details."
            else:
                response = f"Disease '{disease_name}' not found. Use `/diseases` to see available options."
            
            await update.message.reply_text(response)
            return
        
        response = self.medical_db.format_disease_response(disease_name)
        await update.message.reply_text(response, parse_mode=ParseMode.MARKDOWN)
    
    async def handle_photo(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle photo messages for analysis"""
        try:
            # Get the largest photo size
            photo = update.message.photo[-1]
            
            # Send processing message
            processing_msg = await update.message.reply_text(
                "🔍 Analyzing image... This may take a few moments."
            )
            
            # Download the photo
            file = await context.bot.get_file(photo.file_id)
            image_bytes = await file.download_as_bytearray()
            
            # Analyze the image
            analysis_result = self.image_analyzer.analyze_image(image_bytes)
            
            if "error" in analysis_result:
                await processing_msg.edit_text(
                    f"❌ Analysis failed: {analysis_result['error']}\n"
                    "Please try with a clearer image or contact support."
                )
                return
            
            # Format and send results
            response = self._format_analysis_response(analysis_result)
            
            await processing_msg.edit_text(response, parse_mode=ParseMode.MARKDOWN)
            
        except Exception as e:
            logger.error(f"Error processing photo: {str(e)}")
            await update.message.reply_text(
                "❌ An error occurred while processing your image. "
                "Please try again with a different photo."
            )
    
    def _format_analysis_response(self, analysis_result: dict) -> str:
        """Format analysis results for user response"""
        overall_condition = analysis_result.get('overall_condition', {})
        primary_condition = overall_condition.get('primary_condition', 'unknown')
        confidence = overall_condition.get('confidence', 0)
        analysis_summary = overall_condition.get('analysis_summary', 'No analysis available')
        
        response = "🔬 **Image Analysis Results**\n\n"
        response += f"📊 **Analysis Summary:**\n{analysis_summary}\n\n"
        
        if primary_condition != 'normal_skin':
            response += f"🎯 **Potential Condition:** {primary_condition.replace('_', ' ').title()}\n"
            response += f"📈 **Confidence Level:** {confidence:.1%}\n\n"
            
            # Get detailed disease information
            disease_info = self.medical_db.get_disease_info(primary_condition)
            if disease_info:
                response += f"📋 **Description:** {disease_info['description']}\n\n"
                response += f"🔍 **Common Symptoms:**\n"
                for symptom in disease_info['symptoms'][:5]:  # Show first 5 symptoms
                    response += f"• {symptom}\n"
                
                response += f"\n💊 **Recommended Treatments:**\n"
                for treatment in disease_info['treatments'][:3]:  # Show first 3 treatments
                    response += f"• {treatment}\n"
                
                response += f"\n💉 **Medications:**\n"
                for medication in disease_info['medications'][:3]:  # Show first 3 medications
                    response += f"• {medication}\n"
                
                # Add button for full information
                response += f"\n📖 Use `/info {primary_condition}` for complete information."
        else:
            response += "✅ **Result:** No significant skin abnormalities detected.\n"
            response += "Your skin appears to be in relatively normal condition."
        
        # Show other potential conditions if any
        all_conditions = overall_condition.get('all_conditions', [])
        if len(all_conditions) > 1:
            response += f"\n\n🔍 **Other Possible Conditions:**\n"
            for condition, conf in all_conditions[1:3]:  # Show top 2 alternatives
                response += f"• {condition.replace('_', ' ').title()} ({conf:.1%})\n"
        
        response += f"\n\n⚠️ **Important Disclaimer:**\n"
        response += "This analysis is for informational purposes only and should not replace professional medical advice. Always consult a healthcare professional for proper diagnosis and treatment."
        
        return response
    
    async def button_callback(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle inline keyboard button callbacks"""
        query = update.callback_query
        await query.answer()
        
        data = query.data
        
        if data == "analyze_image":
            await query.edit_message_text(
                "📸 Please send me a clear photo of the affected skin area for analysis.",
                parse_mode=ParseMode.MARKDOWN
            )
        
        elif data == "list_diseases":
            await self.diseases_command(update, context)
        
        elif data == "search_symptoms":
            await query.edit_message_text(
                "🔍 Please describe the symptoms you're experiencing, separated by commas.\n"
                "Example: `redness, itching, scaling`\n\n"
                "Or use the command: `/symptoms redness, itching, scaling`",
                parse_mode=ParseMode.MARKDOWN
            )
        
        elif data == "help":
            await self.help_command(update, context)
        
        elif data.startswith("info_"):
            disease_name = data[5:]  # Remove "info_" prefix
            disease_info = self.medical_db.get_disease_info(disease_name)
            if disease_info:
                response = self.medical_db.format_disease_response(disease_name)
                await query.edit_message_text(response, parse_mode=ParseMode.MARKDOWN)
            else:
                await query.edit_message_text("Disease information not found.")
    
    async def error_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle errors"""
        logger.error(f"Update {update} caused error {context.error}")
        
        if update and update.effective_message:
            await update.effective_message.reply_text(
                "❌ An error occurred. Please try again or contact support."
            )

def main():
    """Main function to run the bot"""
    if not config.TELEGRAM_BOT_TOKEN or config.TELEGRAM_BOT_TOKEN == 'YOUR_BOT_TOKEN_HERE':
        print("❌ Error: Please set your Telegram bot token in the .env file")
        print("1. Copy env_example.txt to .env")
        print("2. Add your bot token from @BotFather")
        return
    
    # Create bot instance
    medical_bot = MedicalTelegramBot()
    
    # Create application
    application = Application.builder().token(config.TELEGRAM_BOT_TOKEN).build()
    
    # Add handlers
    application.add_handler(CommandHandler("start", medical_bot.start_command))
    application.add_handler(CommandHandler("help", medical_bot.help_command))
    application.add_handler(CommandHandler("analyze", medical_bot.analyze_command))
    application.add_handler(CommandHandler("diseases", medical_bot.diseases_command))
    application.add_handler(CommandHandler("symptoms", medical_bot.symptoms_command))
    application.add_handler(CommandHandler("info", medical_bot.info_command))
    
    # Handle photos
    application.add_handler(MessageHandler(filters.PHOTO, medical_bot.handle_photo))
    
    # Handle button callbacks
    application.add_handler(CallbackQueryHandler(medical_bot.button_callback))
    
    # Add error handler
    application.add_error_handler(medical_bot.error_handler)
    
    # Start the bot
    print("🤖 Medical Diagnosis Bot is starting...")
    print("Press Ctrl+C to stop the bot")
    
    try:
        application.run_polling(allowed_updates=Update.ALL_TYPES)
    except KeyboardInterrupt:
        print("\n🛑 Bot stopped by user")
    except Exception as e:
        print(f"❌ Error starting bot: {str(e)}")

if __name__ == '__main__':
    main()
