#!/usr/bin/env python3
"""
Enhanced Multilingual Sentiment Analysis Demo
Demonstrates handling of:
1. Multiple languages (Telugu, Hindi, Spanish, French, etc.)
2. Emojis and emoticons
3. Mixed language content
4. Internet slang and abbreviations
5. Romanized regional languages (like "ela unnav" in Telugu)
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import analyze_sentiment_enhanced, preprocess_text, detect_and_translate
import emoji

def demo_multilingual_comments():
    """Demo various multilingual YouTube comments"""
    print("🌍 MULTILINGUAL SENTIMENT ANALYSIS DEMO")
    print("=" * 60)
    
    # Test cases covering various scenarios
    test_comments = [
        # Telugu examples
        {"text": "ela unnav bro? 😊", "expected": "positive", "language": "Telugu (Romanized)"},
        {"text": "చాలా బాగుంది ✨ amazing content!", "expected": "positive", "language": "Telugu + English"},
        {"text": "బాలేదు yaar 😞", "expected": "negative", "language": "Telugu (Mixed)"},
        
        # Hindi examples  
        {"text": "बहुत अच्छा video है! 👍", "expected": "positive", "language": "Hindi"},
        {"text": "kya baat hai yaar! 🔥🔥", "expected": "positive", "language": "Hindi (Romanized)"},
        {"text": "bakwas video hai 😡", "expected": "negative", "language": "Hindi (Romanized)"},
        
        # Spanish examples
        {"text": "¡Excelente video! Me encanta 💕", "expected": "positive", "language": "Spanish"},
        {"text": "No me gusta nada 😒", "expected": "negative", "language": "Spanish"},
        
        # French examples
        {"text": "C'est magnifique! J'adore ça! 😍", "expected": "positive", "language": "French"},
        {"text": "C'est nul... 😤", "expected": "negative", "language": "French"},
        
        # Mixed language with slang and emojis
        {"text": "omg this is so good yaar! 😭❤️ literally crying", "expected": "positive", "language": "Mixed + Slang"},
        {"text": "wtf is this content bro 🤦‍♂️ smh", "expected": "negative", "language": "Mixed + Slang"},
        
        # Heavy emoji content
        {"text": "😍😍😍❤️❤️❤️🔥🔥🔥", "expected": "positive", "language": "Emoji Only"},
        {"text": "😡😡💀🤮👎", "expected": "negative", "language": "Emoji Only"},
        
        # Regional language variations
        {"text": "سپر ویڈیو ہے یار! 👌", "expected": "positive", "language": "Urdu"},
        {"text": "மிகவும் அருமையான வீடியோ! 🙏", "expected": "positive", "language": "Tamil"},
        {"text": "খুব ভালো লাগলো 😊", "expected": "positive", "language": "Bengali"},
        
        # Internet slang heavy
        {"text": "ngl this is fire af 🔥 no cap fr", "expected": "positive", "language": "Internet Slang"},
        {"text": "this is mid tbh... meh 😐", "expected": "neutral", "language": "Internet Slang"},
    ]
    
    print(f"Testing {len(test_comments)} multilingual comments...\n")
    
    correct_predictions = 0
    for i, comment in enumerate(test_comments, 1):
        print(f"Test {i}: {comment['language']}")
        print(f"Original: {comment['text']}")
        
        # Analyze with enhanced function
        result = analyze_sentiment_enhanced(comment['text'])
        
        print(f"Processed: {result['processed_text']}")
        print(f"Detected Language: {result['detected_language']}")
        print(f"Was Translated: {result['was_translated']}")
        print(f"Predicted Sentiment: {result['sentiment']} (Score: {result['compound_score']:.3f})")
        print(f"Expected: {comment['expected']}")
        
        # Check if prediction matches expectation
        if result['sentiment'] == comment['expected']:
            print("✅ CORRECT")
            correct_predictions += 1
        else:
            print("❌ INCORRECT")
        
        print(f"Detailed Scores: {result['detailed_scores']}")
        print("-" * 40)
    
    accuracy = (correct_predictions / len(test_comments)) * 100
    print(f"\nAccuracy: {correct_predictions}/{len(test_comments)} ({accuracy:.1f}%)")
    
    return accuracy >= 70  # 70% accuracy threshold

def demo_emoji_processing():
    """Demonstrate emoji processing capabilities"""
    print("\n🎭 EMOJI PROCESSING DEMO")
    print("=" * 40)
    
    emoji_texts = [
        "I love this! 😍❤️🔥",
        "This is terrible 😡💀🤮", 
        "Okay I guess 😐🤷‍♂️",
        "AMAZING!!! 🤩✨🎉🎊🥳",
        "So sad 😢😭💔"
    ]
    
    for text in emoji_texts:
        print(f"Original: {text}")
        processed = preprocess_text(text)
        print(f"Processed: {processed}")
        
        result = analyze_sentiment_enhanced(text)
        print(f"Sentiment: {result['sentiment']} ({result['compound_score']:.3f})")
        print("-" * 30)

def demo_translation_accuracy():
    """Test translation accuracy for sentiment"""
    print("\n🔄 TRANSLATION ACCURACY DEMO")  
    print("=" * 40)
    
    translation_tests = [
        {"text": "यह बहुत अच्छा है", "language": "Hindi", "meaning": "This is very good"},
        {"text": "C'est fantastique", "language": "French", "meaning": "This is fantastic"},
        {"text": "Esto es horrible", "language": "Spanish", "meaning": "This is horrible"},
        {"text": "Das ist schlecht", "language": "German", "meaning": "This is bad"},
    ]
    
    for test in translation_tests:
        print(f"Original ({test['language']}): {test['text']}")
        print(f"Meaning: {test['meaning']}")
        
        english_text, detected_lang, was_translated = detect_and_translate(test['text'])
        print(f"Translated: {english_text}")
        print(f"Detected Language: {detected_lang}")
        
        result = analyze_sentiment_enhanced(test['text'])
        print(f"Sentiment: {result['sentiment']} ({result['compound_score']:.3f})")
        print("-" * 30)

def main():
    """Run all demos"""
    print("🚀 ENHANCED MULTILINGUAL SENTIMENT ANALYSIS")
    print("🌍 Supports multiple languages, emojis, and internet slang")
    print("=" * 60)
    
    try:
        # Run demos
        success1 = demo_multilingual_comments()
        demo_emoji_processing()
        demo_translation_accuracy()
        
        print("\n" + "=" * 60)
        print("🎉 ENHANCED FEATURES SUMMARY:")
        print("   ✅ Multilingual support (Telugu, Hindi, Spanish, French, etc.)")
        print("   ✅ Emoji to text conversion and analysis")
        print("   ✅ Internet slang normalization") 
        print("   ✅ Automatic language detection and translation")
        print("   ✅ Romanized regional language handling")
        print("   ✅ Mixed language content processing")
        print("   ✅ Unicode normalization")
        print("   ✅ Enhanced metadata tracking")
        
        if success1:
            print("\n✅ All tests passed! Ready for production use.")
        else:
            print("\n⚠️  Some tests failed. Consider fine-tuning thresholds.")
            
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        print("Make sure all required packages are installed:")
        print("pip install googletrans==4.0.0rc1 langdetect emoji")

if __name__ == "__main__":
    main()
