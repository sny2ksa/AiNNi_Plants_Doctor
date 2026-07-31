# install.py
"""
Installation and verification script for Plant Disease Detection App
Run this script first to install all dependencies
"""

import subprocess
import sys
import os
import importlib
import platform

def check_python_version():
    """Check if Python version is 3.11.9"""
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor == 11 and version.micro == 9:
        print("✅ Python 3.11.9 detected")
        return True
    elif version.major == 3 and version.minor == 11:
        print(f"⚠️ Python {version.major}.{version.minor}.{version.micro} detected (3.11.9 recommended)")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} detected. Please use Python 3.11.9")
        return False

def install_packages():
    """Install required packages from requirements.txt"""
    print("\n📦 Installing required packages...")
    
    # Upgrade pip first
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
    
    # Install requirements
    requirements_file = os.path.join(os.path.dirname(__file__), "requirements.txt")
    if os.path.exists(requirements_file):
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", requirements_file])
    else:
        # Fallback to manual installation
        packages = [
            "PyQt5==5.15.9",
            "opencv-python==4.8.1.78",
            "pillow==10.1.0",
            "numpy==1.24.3",
            "pyttsx3==2.90",
            "ultralytics==8.0.215",
            "torch==2.0.1",
            "torchvision==0.15.2",
            "qdarkstyle==3.2.3"
        ]
        for package in packages:
            print(f"  Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
    
    print("✅ All packages installed")

def verify_imports():
    """Verify all required packages can be imported"""
    print("\n🔍 Verifying imports...")
    
    required_modules = [
        "PyQt5",
        "cv2",
        "PIL",
        "numpy",
        "pyttsx3",
        "ultralytics",
        "torch",
        "torchvision",
        "qdarkstyle"
    ]
    
    all_ok = True
    for module in required_modules:
        try:
            importlib.import_module(module)
            print(f"  ✅ {module}")
        except ImportError as e:
            print(f"  ❌ {module}: {e}")
            all_ok = False
    
    return all_ok

def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating directories...")
    
    directories = [
        "languages",
        "models",
        "images",
        "logs"
    ]
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"  Created: {directory}")
        else:
            print(f"  Exists: {directory}")

def create_language_files():
    """Create default language files"""
    print("\n🌍 Creating language files...")
    
    # English
    en_data = {
        "app_title": "Plant Disease Detection System",
        "main_tab": "Detection",
        "settings_tab": "Settings",
        "about_tab": "About",
        "select_image": "Select Image",
        "capture_image": "Capture Image",
        "detect_disease": "Detect Disease",
        "result": "Result",
        "confidence": "Confidence",
        "disease": "Disease",
        "healthy": "Healthy",
        "language": "Language",
        "theme": "Theme",
        "light": "Light",
        "dark": "Dark",
        "voice_guidance": "Voice Guidance",
        "save_model_path": "Model Path",
        "select_model": "Select Model",
        "app_name": "Plant Disease Detection",
        "version": "Version 1.0",
        "description": "AI-powered plant disease detection application",
        "about_text": "This application uses deep learning to detect plant diseases from images.",
        "confirm": "Confirm",
        "cancel": "Cancel",
        "processing": "Processing...",
        "please_wait": "Please wait...",
        "no_image": "No image selected",
        "error": "Error",
        "success": "Success"
    }
    
    # Urdu
    ur_data = {
        "app_title": "پودوں کی بیماریوں کی شناخت کا نظام",
        "main_tab": "شناخت",
        "settings_tab": "ترتیبات",
        "about_tab": "تعارف",
        "select_image": "تصویر منتخب کریں",
        "capture_image": "تصویر لیں",
        "detect_disease": "بیماری کی نشاندہی کریں",
        "result": "نتیجہ",
        "confidence": "اعتماد",
        "disease": "بیماری",
        "healthy": "صحت مند",
        "language": "زبان",
        "theme": "تھیم",
        "light": "روشن",
        "dark": "اندھیرا",
        "voice_guidance": "وائس گائیڈنس",
        "save_model_path": "ماڈل کا راستہ",
        "select_model": "ماڈل منتخب کریں",
        "app_name": "پودوں کی بیماریوں کی شناخت",
        "version": "ورژن 1.0",
        "description": "مصنوعی ذہانت سے چلنے والی پودوں کی بیماریوں کی شناخت کی ایپ",
        "about_text": "یہ ایپلیکیشن پودوں کی بیماریوں کی شناخت کے لیے گہری تعلیم کا استعمال کرتی ہے۔",
        "confirm": "تصدیق کریں",
        "cancel": "منسوخ کریں",
        "processing": "پروسیسنگ...",
        "please_wait": "براہ کرم انتظار کریں...",
        "no_image": "کوئی تصویر منتخب نہیں کی گئی",
        "error": "خرابی",
        "success": "کامیابی"
    }
    
    # Arabic
    ar_data = {
        "app_title": "نظام تشخيص أمراض النبات",
        "main_tab": "التشخيص",
        "settings_tab": "الإعدادات",
        "about_tab": "حول",
        "select_image": "اختر صورة",
        "capture_image": "التقاط صورة",
        "detect_disease": "تشخيص المرض",
        "result": "النتيجة",
        "confidence": "الثقة",
        "disease": "المرض",
        "healthy": "صحي",
        "language": "اللغة",
        "theme": "السمة",
        "light": "فاتح",
        "dark": "داكن",
        "voice_guidance": "التوجيه الصوتي",
        "save_model_path": "مسار النموذج",
        "select_model": "اختر النموذج",
        "app_name": "تشخيص أمراض النبات",
        "version": "الإصدار 1.0",
        "description": "تطبيق تشخيص أمراض النبات بالذكاء الاصطناعي",
        "about_text": "يستخدم هذا التطبيق التعلم العميق لتشخيص أمراض النبات من الصور.",
        "confirm": "تأكيد",
        "cancel": "إلغاء",
        "processing": "جاري المعالجة...",
        "please_wait": "يرجى الانتظار...",
        "no_image": "لم يتم اختيار صورة",
        "error": "خطأ",
        "success": "نجاح"
    }
    
    # Save language files
    languages = {
        "en": en_data,
        "ur": ur_data,
        "ar": ar_data
    }
    
    for lang_code, data in languages.items():
        file_path = os.path.join("languages", f"{lang_code}.json")
        import json
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"  Created: {file_path}")

def main():
    """Main installation function"""
    print("="*60)
    print("PLANT DISEASE DETECTION APP - INSTALLATION")
    print("="*60)
    
    # Check Python version
    if not check_python_version():
        print("\n⚠️ Please install Python 3.11.9 from https://www.python.org/downloads/")
        return
    
    # Install packages
    install_packages()
    
    # Verify imports
    if not verify_imports():
        print("\n⚠️ Some packages failed to import. Please check the errors above.")
        return
    
    # Create directories
    create_directories()
    
    # Create language files
    create_language_files()
    
    print("\n" + "="*60)
    print("✅ INSTALLATION COMPLETE!")
    print("="*60)
    print("\nTo run the application:")
    print("  python app.py")
    print("\nTo install model weights:")
    print("  Place your .pt model file in the 'models' directory")
    print("  Or select it from Settings tab")

if __name__ == "__main__":
    main()