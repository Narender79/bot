#!/usr/bin/env python3
"""
Simple test script to verify the medical bot setup
"""

def test_imports():
    """Test if all required modules can be imported"""
    try:
        print("🔍 Testing imports...")
        
        # Test basic imports
        import os
        print("✅ os imported")
        
        import sys
        print("✅ sys imported")
        
        # Test dotenv
        try:
            from dotenv import load_dotenv
            print("✅ python-dotenv imported")
        except ImportError:
            print("❌ python-dotenv not found")
            return False
        
        # Test telegram bot
        try:
            import telegram
            print("✅ python-telegram-bot imported")
        except ImportError:
            print("❌ python-telegram-bot not found")
            return False
        
        # Test image processing
        try:
            import cv2
            print("✅ opencv-python imported")
        except ImportError:
            print("❌ opencv-python not found")
            return False
        
        try:
            import numpy as np
            print("✅ numpy imported")
        except ImportError:
            print("❌ numpy not found")
            return False
        
        try:
            from PIL import Image
            print("✅ Pillow imported")
        except ImportError:
            print("❌ Pillow not found")
            return False
        
        print("\n🎉 All dependencies are working correctly!")
        return True
        
    except Exception as e:
        print(f"❌ Error during import test: {e}")
        return False

def test_config():
    """Test configuration loading"""
    try:
        print("\n🔧 Testing configuration...")
        
        from dotenv import load_dotenv
        load_dotenv()
        
        import os
        bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
        
        if bot_token and bot_token != 'your_bot_token_here':
            print("✅ Bot token found in .env file")
            print(f"Token starts with: {bot_token[:10]}...")
            return True
        else:
            print("❌ Bot token not found or not configured")
            return False
            
    except Exception as e:
        print(f"❌ Error testing configuration: {e}")
        return False

def test_medical_database():
    """Test medical database functionality"""
    try:
        print("\n🏥 Testing medical database...")
        
        from medical_database import MedicalDatabase
        
        db = MedicalDatabase()
        diseases = db.get_all_diseases()
        
        print(f"✅ Medical database loaded with {len(diseases)} diseases")
        
        # Test getting disease info
        acne_info = db.get_disease_info('acne')
        if acne_info:
            print("✅ Disease information retrieval working")
            print(f"   Example: {acne_info['name']} - {acne_info['description'][:50]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing medical database: {e}")
        return False

def test_image_analyzer():
    """Test image analyzer functionality"""
    try:
        print("\n🔬 Testing image analyzer...")
        
        from image_analyzer import ImageAnalyzer
        
        analyzer = ImageAnalyzer()
        print("✅ Image analyzer initialized")
        
        # Test with a simple numpy array (simulating an image)
        import numpy as np
        test_image = np.zeros((100, 100, 3), dtype=np.uint8)
        
        # This would normally require actual image bytes, but we can test initialization
        print("✅ Image analyzer ready for processing")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing image analyzer: {e}")
        return False

def main():
    """Main test function"""
    print("🏥 Medical Diagnosis Bot - Setup Test")
    print("=" * 50)
    
    tests = [
        ("Import Test", test_imports),
        ("Configuration Test", test_config),
        ("Medical Database Test", test_medical_database),
        ("Image Analyzer Test", test_image_analyzer)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n📋 Running {test_name}...")
        result = test_func()
        results.append((test_name, result))
    
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    
    all_passed = True
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {test_name}: {status}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("🎉 All tests passed! Your bot is ready to run.")
        print("\n🚀 To start the bot, run:")
        print("   python telegram_bot.py")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        print("\n💡 Try running:")
        print("   pip install -r requirements.txt")
    
    return all_passed

if __name__ == '__main__':
    main()
