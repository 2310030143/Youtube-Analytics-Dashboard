#!/usr/bin/env python3
"""
VADER Sentiment Analysis Demo for YouTube Channel Insights Dashboard
This script demonstrates the enhanced social media sentiment analysis capabilities.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def demo_vader_sentiment():
    """Demonstrate VADER sentiment analysis on social media text"""
    print("🎭 VADER Sentiment Analysis Demo (Social Media Optimized)")
    print("=" * 60)
    
    try:
        from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
        analyzer = SentimentIntensityAnalyzer()
        
        # Social media style comments (typical YouTube comments)
        social_media_comments = [
            "This video is AMAZING!!! 😍😍😍",
            "OMG I love this so much!! ❤️❤️",
            "This is literally the BEST channel ever!!!",
            "Meh, it's okay I guess... 😐",
            "Not really my thing but whatever",
            "This is terrible 😤 waste of time",
            "I HATE this!!! 😡😡😡 worst video ever",
            "Pretty good video 👍 thanks for sharing",
            "Could be better but not bad",
            "YESSS!! This is what I needed! 🔥🔥🔥",
            "Boring... 😴 fell asleep watching",
            "Amazing content! Keep it up! 🚀✨"
        ]
        
        print("Analyzing social media comments with VADER:")
        print("-" * 60)
        
        for comment in social_media_comments:
            scores = analyzer.polarity_scores(comment)
            compound = scores['compound']
            
            if compound >= 0.05:
                sentiment = "😊 Positive"
                color = "🟢"
            elif compound <= -0.05:
                sentiment = "😞 Negative"
                color = "🔴"
            else:
                sentiment = "😐 Neutral"
                color = "🟡"
            
            print(f"{color} {sentiment} (Score: {compound:+.3f})")
            print(f"   Comment: \"{comment}\"")
            print(f"   Detailed: pos={scores['pos']:.2f}, neu={scores['neu']:.2f}, neg={scores['neg']:.2f}")
            print()
        
        print("✅ VADER Sentiment Analysis Features:")
        print("   • Understands emojis and emoticons")
        print("   • Recognizes capitalization (ALL CAPS = more intense)")
        print("   • Handles punctuation emphasis (!!!, ???)")
        print("   • Optimized for social media language")
        print("   • Provides detailed sentiment breakdown")
        
        return True
        
    except Exception as e:
        print(f"❌ VADER sentiment analysis demo failed: {e}")
        return False

def compare_sentiment_methods():
    """Compare VADER vs TextBlob for social media content"""
    print("\n🔍 Comparison: VADER vs TextBlob for Social Media")
    print("=" * 60)
    
    try:
        from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
        from textblob import TextBlob
        
        analyzer = SentimentIntensityAnalyzer()
        
        test_comments = [
            "This is AWESOME!!! 😍😍😍",
            "I love this soooo much ❤️❤️❤️",
            "This sucks... 😤",
            "Pretty good 👍",
            "OMG YES!! This is perfect! 🔥🔥"
        ]
        
        print("Comment Analysis Comparison:")
        print("-" * 60)
        
        for comment in test_comments:
            # VADER Analysis
            vader_scores = analyzer.polarity_scores(comment)
            vader_compound = vader_scores['compound']
            
            # TextBlob Analysis
            blob = TextBlob(comment)
            textblob_polarity = blob.sentiment.polarity
            
            print(f"Comment: \"{comment}\"")
            print(f"  VADER:    {vader_compound:+.3f} ({'Positive' if vader_compound >= 0.05 else 'Negative' if vader_compound <= -0.05 else 'Neutral'})")
            print(f"  TextBlob: {textblob_polarity:+.3f} ({'Positive' if textblob_polarity > 0.1 else 'Negative' if textblob_polarity < -0.1 else 'Neutral'})")
            print()
        
        print("🎯 Why VADER is Better for Social Media:")
        print("   • Handles emojis and social media language")
        print("   • Understands intensity (ALL CAPS, multiple punctuation)")
        print("   • Pre-trained on social media data")
        print("   • Better performance on short, informal text")
        
        return True
        
    except Exception as e:
        print(f"❌ Comparison demo failed: {e}")
        return False

def main():
    """Main demo function"""
    print("🚀 Enhanced YouTube Channel Insights Dashboard")
    print("📊 Now with VADER Sentiment Analysis!")
    print("=" * 60)
    
    demos = [
        ("VADER Sentiment Analysis", demo_vader_sentiment),
        ("VADER vs TextBlob Comparison", compare_sentiment_methods),
    ]
    
    for demo_name, demo_func in demos:
        print(f"\n🔍 {demo_name}...")
        demo_func()
    
    print("\n" + "=" * 60)
    print("🎉 Enhanced Sentiment Analysis Ready!")
    print("\n🚀 New Features:")
    print("   ✅ VADER sentiment analysis optimized for social media")
    print("   ✅ Emoji and emoticon recognition")
    print("   ✅ Intensity scoring for sentiment strength")
    print("   ✅ Better handling of YouTube comment language")
    print("   ✅ Detailed sentiment scores in results")
    print("\n🌐 Start the application: python app.py")
    print("📱 Access at: http://localhost:5001")

if __name__ == "__main__":
    main()
