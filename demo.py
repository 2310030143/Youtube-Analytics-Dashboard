#!/usr/bin/env python3
"""
Demo script for YouTube Channel Insights Dashboard
This script demonstrates the application's capabilities with sample data.
"""

import os
import sys
import json
from pathlib import Path

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def demo_sentiment_analysis():
    """Demonstrate sentiment analysis capabilities"""
    print("🎭 Sentiment Analysis Demo")
    print("-" * 40)
    
    try:
        from textblob import TextBlob
        
        sample_comments = [
            "This video is absolutely amazing! Great work!",
            "I love this content, keep it up!",
            "This is okay, nothing special",
            "Not sure what to think about this",
            "This is terrible, I hate it!",
            "Worst video ever, complete waste of time"
        ]
        
        for comment in sample_comments:
            blob = TextBlob(comment)
            polarity = blob.sentiment.polarity
            
            if polarity > 0.1:
                sentiment = "😊 Positive"
            elif polarity < -0.1:
                sentiment = "😞 Negative"
            else:
                sentiment = "😐 Neutral"
            
            print(f"{sentiment}: \"{comment}\" (Score: {polarity:.2f})")
        
        print("\n✅ Sentiment analysis working correctly!")
        return True
        
    except Exception as e:
        print(f"❌ Sentiment analysis demo failed: {e}")
        return False

def demo_api_structure():
    """Demonstrate the API response structure"""
    print("\n📊 API Response Structure Demo")
    print("-" * 40)
    
    sample_response = {
        "channel": {
            "id": "UCrAOnWAeKjNdKtTTdGanIBQ",
            "title": "Sample Channel",
            "description": "A sample YouTube channel for demonstration",
            "subscriber_count": "1000000",
            "view_count": "50000000",
            "video_count": "500",
            "created_date": "2015-01-01T00:00:00Z",
            "thumbnail": "https://example.com/thumbnail.jpg",
            "social_links": []
        },
        "playlists": [
            {
                "id": "PLrAOnWAeKjNdKtTTdGanIBQ",
                "title": "Sample Playlist",
                "description": "A sample playlist",
                "video_count": 25,
                "thumbnail": "https://example.com/playlist.jpg",
                "youtube_url": "https://youtube.com/playlist?list=PLrAOnWAeKjNdKtTTdGanIBQ"
            }
        ],
        "sentiment_analysis": [
            {
                "video": {
                    "id": "dQw4w9WgXcQ",
                    "title": "Sample Video",
                    "description": "A sample video",
                    "published_at": "2023-01-01T00:00:00Z",
                    "thumbnail": "https://example.com/video.jpg"
                },
                "sentiment_breakdown": {
                    "positive": 45.5,
                    "neutral": 35.2,
                    "negative": 19.3
                },
                "total_comments": 150,
                "sample_comments": {
                    "positive": [
                        {"text": "Great video!", "author": "User1"},
                        {"text": "Love it!", "author": "User2"}
                    ],
                    "neutral": [
                        {"text": "Okay video", "author": "User3"}
                    ],
                    "negative": [
                        {"text": "Not good", "author": "User4"}
                    ]
                }
            }
        ]
    }
    
    print(json.dumps(sample_response, indent=2))
    print("\n✅ This is the structure of data returned by /api/analyze endpoint")
    return True

def demo_flask_app():
    """Demonstrate Flask app functionality"""
    print("\n🌐 Flask Application Demo")
    print("-" * 40)
    
    try:
        from app import app
        
        print("Available routes:")
        for rule in app.url_map.iter_rules():
            print(f"  • {rule.rule} [{', '.join(rule.methods)}]")
        
        print("\n✅ Flask application loaded successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Flask app demo failed: {e}")
        return False

def demo_features():
    """Demonstrate key features"""
    print("\n🚀 Key Features Demo")
    print("-" * 40)
    
    features = [
        "📈 Channel Analytics - Complete channel statistics",
        "📋 Playlist Listing - All public playlists with metadata",
        "🎭 Sentiment Analysis - Comment analysis with visual charts",
        "📱 Responsive Design - Mobile and desktop compatible",
        "🔒 Secure API Integration - Environment-based configuration",
        "⚡ Fast Performance - Optimized API calls",
        "🎨 Interactive Charts - Powered by Chart.js",
        "🛡️ Error Handling - Comprehensive error management"
    ]
    
    for feature in features:
        print(f"  {feature}")
    
    print("\n✅ All features ready for use!")
    return True

def main():
    """Main demo function"""
    print("🎯 YouTube Channel Insights Dashboard - Demo")
    print("=" * 60)
    
    demos = [
        ("Sentiment Analysis", demo_sentiment_analysis),
        ("API Structure", demo_api_structure),
        ("Flask Application", demo_flask_app),
        ("Key Features", demo_features),
    ]
    
    for demo_name, demo_func in demos:
        print(f"\n🔍 {demo_name}...")
        demo_func()
    
    print("\n" + "=" * 60)
    print("🎉 Demo Complete!")
    print("\n🚀 Ready to start the application?")
    print("   1. Configure your YouTube API key in .env file")
    print("   2. Run: python app.py")
    print("   3. Open: http://localhost:5000")
    print("\n📚 See QUICKSTART.md for detailed instructions")

if __name__ == "__main__":
    main()
