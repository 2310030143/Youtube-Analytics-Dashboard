#!/usr/bin/env python3
"""
Test script for YouTube Channel Insights Dashboard
This script performs basic tests to ensure the application is working correctly.
"""

import sys
import os
import requests
import json
from pathlib import Path

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test that all required modules can be imported"""
    try:
        import flask
        import flask_cors
        import requests
        import textblob
        from dotenv import load_dotenv
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_app_creation():
    """Test that the Flask app can be created"""
    try:
        from app import app
        print("✅ Flask app created successfully")
        return True
    except Exception as e:
        print(f"❌ Flask app creation failed: {e}")
        return False

def test_env_loading():
    """Test that environment variables can be loaded"""
    try:
        from dotenv import load_dotenv
        load_dotenv()
        api_key = os.getenv('YOUTUBE_API_KEY')
        
        if api_key and api_key != 'your_youtube_api_key_here':
            print("✅ Environment variables loaded")
            return True
        else:
            print("⚠️  API key not configured in .env file")
            return False
    except Exception as e:
        print(f"❌ Environment loading failed: {e}")
        return False

def test_sentiment_analysis():
    """Test sentiment analysis functionality"""
    try:
        from textblob import TextBlob
        
        # Test positive sentiment
        positive_text = "This is amazing! I love it!"
        blob = TextBlob(positive_text)
        assert blob.sentiment.polarity > 0, "Positive sentiment not detected"
        
        # Test negative sentiment  
        negative_text = "This is terrible! I hate it!"
        blob = TextBlob(negative_text)
        assert blob.sentiment.polarity < 0, "Negative sentiment not detected"
        
        print("✅ Sentiment analysis working")
        return True
    except Exception as e:
        print(f"❌ Sentiment analysis failed: {e}")
        return False

def test_flask_routes():
    """Test that Flask routes are accessible"""
    try:
        from app import app
        
        with app.test_client() as client:
            # Test main route
            response = client.get('/')
            assert response.status_code == 200, "Main route not accessible"
            
            # Test new API routes (should fail without proper data, but route should exist)
            test_routes = [
                '/api/search-channels',
                '/api/channel-summary',
                '/api/channel-analytics',
                '/api/channel-playlists',
                '/api/sentiment-analysis'
            ]
            
            for route in test_routes:
                response = client.post(route, json={})
                assert response.status_code in [400, 500], f"Route {route} not accessible"
            
        print("✅ Flask routes accessible")
        return True
    except Exception as e:
        print(f"❌ Flask routes test failed: {e}")
        return False

def test_file_structure():
    """Test that all required files exist"""
    required_files = [
        'app.py',
        'requirements.txt',
        'README.md',
        '.env.example',
        'templates/index.html',
        'static/css/style.css',
        'Procfile'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)
    
    if missing_files:
        print(f"❌ Missing files: {', '.join(missing_files)}")
        return False
    else:
        print("✅ All required files present")
        return True

def main():
    """Main test function"""
    print("🧪 YouTube Channel Insights Dashboard - Test Suite")
    print("=" * 60)
    
    tests = [
        ("File Structure", test_file_structure),
        ("Imports", test_imports),
        ("App Creation", test_app_creation),
        ("Environment Loading", test_env_loading),
        ("Sentiment Analysis", test_sentiment_analysis),
        ("Flask Routes", test_flask_routes),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🔍 Testing {test_name}...")
        if test_func():
            passed += 1
    
    print("\n" + "=" * 60)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The application is ready to use.")
    else:
        print("⚠️  Some tests failed. Please check the issues above.")
        
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
