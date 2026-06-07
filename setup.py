#!/usr/bin/env python3
"""
Setup script for YouTube Channel Insights Dashboard
This script helps with initial setup and configuration checks.
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    return True

def check_virtual_environment():
    """Check if virtual environment is activated"""
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("✅ Virtual environment is activated")
        return True
    print("⚠️  Virtual environment is not activated")
    return False

def check_dependencies():
    """Check if all required dependencies are installed"""
    required_packages = [
        'flask',
        'flask_cors',
        'requests',
        'dotenv',
        'textblob',
        'gunicorn'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing_packages.append(package)
    
    return len(missing_packages) == 0

def check_env_file():
    """Check if .env file exists and has required variables"""
    env_path = Path('.env')
    
    if not env_path.exists():
        print("❌ .env file not found")
        print("📝 Please copy .env.example to .env and configure your API key")
        return False
    
    with open('.env', 'r') as f:
        content = f.read()
        
    if 'YOUTUBE_API_KEY=your_youtube_api_key_here' in content:
        print("⚠️  .env file exists but API key is not configured")
        print("📝 Please update YOUTUBE_API_KEY in .env file")
        return False
    
    print("✅ .env file configured")
    return True

def download_nltk_data():
    """Download required NLTK data"""
    try:
        import nltk
        nltk.download('punkt', quiet=True)
        print("✅ NLTK data downloaded")
        return True
    except Exception as e:
        print(f"❌ Failed to download NLTK data: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 YouTube Channel Insights Dashboard - Setup Check")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check virtual environment
    venv_ok = check_virtual_environment()
    
    # Check dependencies
    deps_ok = check_dependencies()
    
    # Check environment file
    env_ok = check_env_file()
    
    # Download NLTK data
    nltk_ok = download_nltk_data()
    
    print("\n" + "=" * 60)
    print("📋 Setup Summary:")
    
    if deps_ok and env_ok and nltk_ok:
        print("✅ All checks passed! You're ready to run the application.")
        print("\n🎯 To start the application:")
        print("   python app.py")
        print("\n🌐 The application will be available at: http://localhost:5000")
    else:
        print("❌ Some issues need to be resolved:")
        
        if not venv_ok:
            print("   • Activate virtual environment: source venv/bin/activate")
        
        if not deps_ok:
            print("   • Install dependencies: pip install -r requirements.txt")
        
        if not env_ok:
            print("   • Configure .env file with your YouTube API key")
        
        if not nltk_ok:
            print("   • Download NLTK data: python -c \"import nltk; nltk.download('punkt')\"")
    
    print("\n📚 For detailed setup instructions, see README.md")

if __name__ == "__main__":
    main()
