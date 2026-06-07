from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
import requests
from datetime import datetime
import re
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from dotenv import load_dotenv
import unicodedata
import logging

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Initialize VADER sentiment analyzer
analyzer = SentimentIntensityAnalyzer()

# Configure logging
logging.basicConfig(level=logging.INFO)

# YouTube API configuration
YOUTUBE_API_KEY = os.getenv('YOUTUBE_API_KEY')
YOUTUBE_API_BASE_URL = 'https://www.googleapis.com/youtube/v3'

class YouTubeAPIError(Exception):
    """Custom exception for YouTube API errors"""
    pass

def get_channel_id_by_name(channel_name):
    """Get channel ID from channel name"""
    try:
        url = f"{YOUTUBE_API_BASE_URL}/search"
        params = {
            'part': 'snippet',
            'q': channel_name,
            'type': 'channel',
            'maxResults': 1,
            'key': YOUTUBE_API_KEY
        }
        
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        if 'items' in data and len(data['items']) > 0:
            return data['items'][0]['snippet']['channelId']
        else:
            raise YouTubeAPIError(f"Channel '{channel_name}' not found")
    except requests.RequestException as e:
        raise YouTubeAPIError(f"Error searching for channel: {str(e)}")

def get_channel_details(channel_id):
    """Get detailed channel information"""
    try:
        url = f"{YOUTUBE_API_BASE_URL}/channels"
        params = {
            'part': 'snippet,statistics,brandingSettings',
            'id': channel_id,
            'key': YOUTUBE_API_KEY
        }
        
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        if 'items' in data and len(data['items']) > 0:
            channel = data['items'][0]
            
            # Extract social media links
            social_links = []
            if 'brandingSettings' in channel and 'channel' in channel['brandingSettings']:
                branding = channel['brandingSettings']['channel']
                if 'unsubscribedTrailer' in branding:
                    social_links.append({'platform': 'YouTube', 'url': f"https://youtube.com/channel/{channel_id}"})
            
            return {
                'id': channel_id,
                'title': channel['snippet']['title'],
                'description': channel['snippet']['description'],
                'subscriber_count': channel['statistics'].get('subscriberCount', 'Hidden'),
                'view_count': channel['statistics'].get('viewCount', 'Unknown'),
                'video_count': channel['statistics'].get('videoCount', 'Unknown'),
                'created_date': channel['snippet']['publishedAt'],
                'thumbnail': channel['snippet']['thumbnails']['high']['url'],
                'social_links': social_links
            }
        else:
            raise YouTubeAPIError("Channel not found")
    except requests.RequestException as e:
        raise YouTubeAPIError(f"Error fetching channel details: {str(e)}")

def get_channel_playlists(channel_id):
    """Get all playlists for a channel"""
    try:
        url = f"{YOUTUBE_API_BASE_URL}/playlists"
        params = {
            'part': 'snippet,contentDetails',
            'channelId': channel_id,
            'maxResults': 50,
            'key': YOUTUBE_API_KEY
        }
        
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        playlists = []
        if 'items' in data:
            for playlist in data['items']:
                playlists.append({
                    'id': playlist['id'],
                    'title': playlist['snippet']['title'],
                    'description': playlist['snippet']['description'],
                    'video_count': playlist['contentDetails']['itemCount'],
                    'thumbnail': playlist['snippet']['thumbnails']['medium']['url'],
                    'youtube_url': f"https://youtube.com/playlist?list={playlist['id']}"
                })
        
        return playlists
    except requests.RequestException as e:
        raise YouTubeAPIError(f"Error fetching playlists: {str(e)}")

def get_recent_videos(channel_id, max_results=5):
    """Get recent videos from a channel"""
    try:
        url = f"{YOUTUBE_API_BASE_URL}/search"
        params = {
            'part': 'snippet',
            'channelId': channel_id,
            'order': 'date',
            'type': 'video',
            'maxResults': max_results,
            'key': YOUTUBE_API_KEY
        }
        
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        videos = []
        if 'items' in data:
            for video in data['items']:
                videos.append({
                    'id': video['id']['videoId'],
                    'title': video['snippet']['title'],
                    'description': video['snippet']['description'],
                    'published_at': video['snippet']['publishedAt'],
                    'thumbnail': video['snippet']['thumbnails']['medium']['url']
                })
        
        return videos
    except requests.RequestException as e:
        raise YouTubeAPIError(f"Error fetching recent videos: {str(e)}")

def get_video_comments(video_id, max_results=100):
    """Get comments for a video"""
    try:
        url = f"{YOUTUBE_API_BASE_URL}/commentThreads"
        params = {
            'part': 'snippet',
            'videoId': video_id,
            'maxResults': max_results,
            'order': 'relevance',
            'key': YOUTUBE_API_KEY
        }
        
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        comments = []
        if 'items' in data:
            for item in data['items']:
                comment = item['snippet']['topLevelComment']['snippet']
                comments.append({
                    'text': comment['textDisplay'],
                    'author': comment['authorDisplayName'],
                    'published_at': comment['publishedAt'],
                    'like_count': comment['likeCount']
                })
        
        return comments
    except requests.RequestException as e:
        # Comments might be disabled, return empty list
        return []

def preprocess_text(text):
    """Basic text preprocessing for better sentiment analysis"""
    try:
        # Normalize unicode characters (handles different character encodings)
        text = unicodedata.normalize('NFKD', text)
        
        # Remove HTML tags
        text = re.sub(r'<[^>]+>', '', text)
        
        # Handle common internet slang/abbreviations
        slang_replacements = {
            'u': 'you',
            'ur': 'your', 
            'omg': 'oh my god',
            'lol': 'laughing out loud',
            'lmao': 'laughing my ass off',
            'wtf': 'what the fuck',
            'tbh': 'to be honest',
            'imo': 'in my opinion',
            'smh': 'shaking my head',
            'fml': 'fuck my life',
            'yolo': 'you only live once',
            'af': 'as fuck',
            'ngl': 'not gonna lie',
            'fr': 'for real'
        }
        
        words = text.lower().split()
        words = [slang_replacements.get(word, word) for word in words]
        text = ' '.join(words)
        
        return text.strip()
    except Exception as e:
        logging.warning(f"Text preprocessing failed: {e}")
        return text

def analyze_sentiment_enhanced(text):
    """Enhanced sentiment analysis with preprocessing"""
    try:
        # Preprocess the text
        preprocessed_text = preprocess_text(text)
        
        # Use VADER on the preprocessed text
        scores = analyzer.polarity_scores(preprocessed_text)
        compound_score = scores['compound']
        
        # Enhanced thresholds based on social media context
        if compound_score >= 0.05:
            sentiment = 'positive'
        elif compound_score <= -0.05:
            sentiment = 'negative'
        else:
            sentiment = 'neutral'
        
        # Return enhanced results with metadata
        return {
            'sentiment': sentiment,
            'compound_score': compound_score,
            'detailed_scores': {
                'positive': scores['pos'],
                'neutral': scores['neu'], 
                'negative': scores['neg']
            },
            'original_text': text,
            'processed_text': preprocessed_text,
            'detected_language': 'en',  # Assume English for now
            'was_translated': False
        }
        
    except Exception as e:
        logging.error(f"Sentiment analysis failed: {e}")
        return {
            'sentiment': 'neutral',
            'compound_score': 0.0,
            'detailed_scores': {'positive': 0, 'neutral': 1, 'negative': 0},
            'original_text': text,
            'processed_text': text,
            'detected_language': 'unknown',
            'was_translated': False
        }

def analyze_sentiment(text):
    """Analyze sentiment of text using VADER (optimized for social media)"""
    try:
        # Clean the text (remove HTML tags if any)
        clean_text = re.sub(r'<[^>]+>', '', text)
        
        # Get VADER sentiment scores
        scores = analyzer.polarity_scores(clean_text)
        
        # VADER returns compound score from -1 to 1
        compound_score = scores['compound']
        
        # More nuanced thresholds for social media content
        if compound_score >= 0.05:
            return 'positive', compound_score
        elif compound_score <= -0.05:
            return 'negative', compound_score
        else:
            return 'neutral', compound_score
    except:
        return 'neutral', 0.0

def perform_sentiment_analysis(videos):
    """Perform enhanced sentiment analysis on video comments using VADER with multilingual support"""
    results = []
    
    for video in videos:
        video_id = video['id']
        comments = get_video_comments(video_id)
        
        if not comments:
            results.append({
                'video': video,
                'sentiment_breakdown': {'positive': 0, 'neutral': 0, 'negative': 0},
                'total_comments': 0,
                'sample_comments': {'positive': [], 'neutral': [], 'negative': []},
                'sentiment_scores': {'avg_positive': 0, 'avg_neutral': 0, 'avg_negative': 0},
                'language_breakdown': {},
                'translation_stats': {'translated': 0, 'original': 0}
            })
            continue
        
        # Analyze sentiment for each comment with enhanced processing
        sentiment_counts = {'positive': 0, 'neutral': 0, 'negative': 0}
        sample_comments = {'positive': [], 'neutral': [], 'negative': []}
        sentiment_scores = {'positive': [], 'neutral': [], 'negative': []}
        language_breakdown = {}
        translation_stats = {'translated': 0, 'original': 0}
        
        for comment in comments:
            # Use enhanced sentiment analysis
            analysis_result = analyze_sentiment_enhanced(comment['text'])
            
            sentiment = analysis_result['sentiment']
            score = analysis_result['compound_score']
            detected_lang = analysis_result['detected_language']
            was_translated = analysis_result['was_translated']
            
            # Update counts
            sentiment_counts[sentiment] += 1
            sentiment_scores[sentiment].append(abs(score))
            
            # Track language breakdown
            if detected_lang in language_breakdown:
                language_breakdown[detected_lang] += 1
            else:
                language_breakdown[detected_lang] = 1
            
            # Track translation statistics
            if was_translated:
                translation_stats['translated'] += 1
            else:
                translation_stats['original'] += 1
            
            # Store enhanced sample comments (up to 3 per category) with metadata
            if len(sample_comments[sentiment]) < 3:
                sample_comments[sentiment].append({
                    'text': comment['text'][:200] + '...' if len(comment['text']) > 200 else comment['text'],
                    'processed_text': analysis_result['processed_text'][:200] + '...' if len(analysis_result['processed_text']) > 200 else analysis_result['processed_text'],
                    'author': comment['author'],
                    'sentiment_score': round(score, 3),
                    'detected_language': detected_lang,
                    'was_translated': was_translated,
                    'detailed_scores': analysis_result['detailed_scores']
                })
        
        # Calculate percentages
        total_comments = len(comments)
        sentiment_breakdown = {
            'positive': round((sentiment_counts['positive'] / total_comments) * 100, 1),
            'neutral': round((sentiment_counts['neutral'] / total_comments) * 100, 1),
            'negative': round((sentiment_counts['negative'] / total_comments) * 100, 1)
        }
        
        # Calculate average sentiment intensity scores
        avg_scores = {}
        for sentiment_type in ['positive', 'neutral', 'negative']:
            if sentiment_scores[sentiment_type]:
                avg_scores[f'avg_{sentiment_type}'] = round(
                    sum(sentiment_scores[sentiment_type]) / len(sentiment_scores[sentiment_type]), 3
                )
            else:
                avg_scores[f'avg_{sentiment_type}'] = 0
        
        # Calculate language percentages
        language_percentages = {}
        for lang, count in language_breakdown.items():
            language_percentages[lang] = round((count / total_comments) * 100, 1)
        
        results.append({
            'video': video,
            'sentiment_breakdown': sentiment_breakdown,
            'total_comments': total_comments,
            'sample_comments': sample_comments,
            'sentiment_scores': avg_scores,
            'language_breakdown': language_percentages,
            'translation_stats': translation_stats
        })
    
    return results


# API Routes

@app.route('/')
def index():
    """Main page - will serve React app in production"""
    return render_template('index.html')

@app.route('/api/search-channels', methods=['POST'])
def search_channels():
    """API endpoint to search for YouTube channels"""
    try:
        data = request.get_json()
        print(data.get('query', ''))
        query = data.get('query', '').strip()
        print(query)
        
        if not query:
            return jsonify({'error': 'Search query is required'}), 400
        
        if not YOUTUBE_API_KEY:
            return jsonify({'error': 'YouTube API key is not configured'}), 500
        
        # Search for channels
        url = f"{YOUTUBE_API_BASE_URL}/search"
        params = {
            'part': 'snippet',
            'q': query,
            'type': 'channel',
            'maxResults': 5,
            'key': YOUTUBE_API_KEY
        }
        
        response = requests.get(url, params=params)
        response.raise_for_status()
        search_data = response.json()
        
        channels = []
        if 'items' in search_data:
            for item in search_data['items']:
                channel_id = item['snippet']['channelId']
                
                # Get detailed channel info
                channel_details = get_channel_details(channel_id)
                channels.append(channel_details)
        
        return jsonify({'channels': channels})
    
    except YouTubeAPIError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'An unexpected error occurred: {str(e)}'}), 500

@app.route('/api/channel-summary', methods=['POST'])
def get_channel_summary():
    """API endpoint to get basic channel summary"""
    try:
        data = request.get_json()
        channel_id = data.get('channel_id', '').strip()
        
        if not channel_id:
            return jsonify({'error': 'Channel ID is required'}), 400
        
        if not YOUTUBE_API_KEY:
            return jsonify({'error': 'YouTube API key is not configured'}), 500
        
        # Get basic channel details
        channel_details = get_channel_details(channel_id)
        
        return jsonify(channel_details)
    
    except YouTubeAPIError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'An unexpected error occurred: {str(e)}'}), 500

@app.route('/api/channel-analytics', methods=['POST'])
def get_channel_analytics():
    """API endpoint to get channel analytics"""
    try:
        data = request.get_json()
        channel_id = data.get('channel_id', '').strip()
        
        if not channel_id:
            return jsonify({'error': 'Channel ID is required'}), 400
        
        if not YOUTUBE_API_KEY:
            return jsonify({'error': 'YouTube API key is not configured'}), 500
        
        # Get detailed channel analytics
        channel_details = get_channel_details(channel_id)
        
        return jsonify(channel_details)
    
    except YouTubeAPIError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'An unexpected error occurred: {str(e)}'}), 500

@app.route('/api/channel-playlists', methods=['POST'])
def get_channel_playlists_api():
    """API endpoint to get channel playlists"""
    try:
        data = request.get_json()
        channel_id = data.get('channel_id', '').strip()
        
        if not channel_id:
            return jsonify({'error': 'Channel ID is required'}), 400
        
        if not YOUTUBE_API_KEY:
            return jsonify({'error': 'YouTube API key is not configured'}), 500
        
        # Get channel playlists
        playlists = get_channel_playlists(channel_id)
        
        return jsonify({'playlists': playlists})
    
    except YouTubeAPIError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'An unexpected error occurred: {str(e)}'}), 500

@app.route('/api/sentiment-analysis', methods=['POST'])
def get_sentiment_analysis():
    """API endpoint to get sentiment analysis"""
    try:
        data = request.get_json()
        channel_id = data.get('channel_id', '').strip()
        
        if not channel_id:
            return jsonify({'error': 'Channel ID is required'}), 400
        
        if not YOUTUBE_API_KEY:
            return jsonify({'error': 'YouTube API key is not configured'}), 500
        
        # Get recent videos and perform sentiment analysis
        recent_videos = get_recent_videos(channel_id)
        sentiment_analysis = perform_sentiment_analysis(recent_videos)
        
        return jsonify({'sentiment_analysis': sentiment_analysis})
    
    except YouTubeAPIError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'An unexpected error occurred: {str(e)}'}), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5002))
    app.run(
    debug=True,
    use_reloader=False,
    host='0.0.0.0',
    port=port
)
