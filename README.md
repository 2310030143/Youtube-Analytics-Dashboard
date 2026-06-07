# YouTube Channel Insights Dashboard

A comprehensive web application that provides detailed analytics, playlist information, and sentiment analysis for YouTube channels using the Google YouTube Data API v3.

## Features

### 🎯 Channel Analytics Dashboard
- **Channel Information**: Title, description, subscriber count, total views, video count
- **Channel Statistics**: Creation date, thumbnail, and social media links
- **Visual Statistics**: Clean, responsive dashboard with organized metrics

### 📋 Channel Playlists Listing
- **Complete Playlist View**: All public playlists from the channel
- **Playlist Details**: Title, description, video count, and direct YouTube links
- **Thumbnail Previews**: Visual representation of each playlist

### 📊 Sentiment Analysis of Recent Videos
- **Automated Analysis**: Analyzes the 5 most recent videos from the channel
- **Comment Processing**: Extracts and analyzes 50-100 comments per video
- **VADER Sentiment Analysis**: Uses VADER (Valence Aware Dictionary and sEntiment Reasoner) optimized for social media
- **Social Media Optimized**: Handles emojis, emoticons, capitalization, and punctuation emphasis
- **Sentiment Categorization**: Classifies comments as Positive, Neutral, or Negative with intensity scores
- **Visual Charts**: Interactive doughnut charts showing sentiment breakdown
- **Sample Comments**: Examples of comments from each sentiment category with sentiment scores

## Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **APIs**: Google YouTube Data API v3
- **Sentiment Analysis**: VADER (Valence Aware Dictionary and sEntiment Reasoner)
- **Visualization**: Chart.js
- **Styling**: Font Awesome icons, responsive CSS

## Prerequisites

- Python 3.7 or higher
- Google Cloud Platform account
- YouTube Data API v3 enabled
- Valid API key

## Installation & Setup

### 1. Clone or Download the Project
```bash
git clone <repository-url>
cd youtube_analytics_app
```

### 2. Set Up Python Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Google Cloud Project and YouTube API

#### Step 1: Create Google Cloud Project
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable billing for the project

#### Step 2: Enable YouTube Data API v3
1. In the Google Cloud Console, navigate to "APIs & Services" > "Library"
2. Search for "YouTube Data API v3"
3. Click on it and press "Enable"

#### Step 3: Create API Credentials
1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "API key"
3. Copy the generated API key
4. (Optional) Restrict the API key to YouTube Data API v3 for security

#### Step 4: Configure API Key
1. Copy the `.env.example` file to `.env`:
   ```bash
   cp .env.example .env
   ```
2. Edit the `.env` file and replace `your_youtube_api_key_here` with your actual API key:
   ```
   YOUTUBE_API_KEY=AIzaSyC-your-actual-api-key-here
   ```

### 5. Install TextBlob Corpora (First Time Only)
```bash
python -c "import nltk; nltk.download('punkt')"
```

### 6. Run the Application
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Usage

### Basic Usage
1. Open your web browser and go to `http://localhost:5000`
2. Enter a YouTube channel name (e.g., "TechCrunch", "NASA") or channel ID
3. Click "Analyze Channel"
4. View the comprehensive dashboard with:
   - Channel analytics and statistics
   - All public playlists
   - Sentiment analysis of recent videos

### Advanced Usage
- **Channel ID**: You can also use a channel ID (starts with "UC" and 24 characters long)
- **API Limits**: The application respects YouTube API quotas and rate limits
- **Error Handling**: Comprehensive error messages for various scenarios

## API Endpoints

### `GET /`
- **Description**: Main dashboard page
- **Returns**: HTML page with the user interface

### `POST /api/analyze`
- **Description**: Analyze a YouTube channel
- **Request Body**:
  ```json
  {
    "channel_input": "channel_name_or_id"
  }
  ```
- **Response**:
  ```json
  {
    "channel": { ... },
    "playlists": [ ... ],
    "sentiment_analysis": [ ... ]
  }
  ```

## Project Structure

```
youtube_analytics_app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .env                  # Environment variables (create this)
├── templates/
│   └── index.html        # Main HTML template
├── static/
│   └── css/
│       └── style.css     # CSS styles
└── README.md            # This file
```

## Configuration

### Environment Variables
- `YOUTUBE_API_KEY`: Your YouTube Data API v3 key (required)
- `FLASK_ENV`: Flask environment (development/production)
- `FLASK_DEBUG`: Enable/disable debug mode

### API Limits
- YouTube Data API v3 has daily quotas
- Default quota: 10,000 units per day
- Monitor usage in Google Cloud Console

## Deployment

### Local Development
The application runs on `http://localhost:5000` by default.

### Production Deployment

#### Using Gunicorn
```bash
pip install gunicorn
gunicorn --bind 0.0.0.0:5000 app:app
```

#### Environment Variables for Production
```bash
export FLASK_ENV=production
export FLASK_DEBUG=False
export YOUTUBE_API_KEY=your_api_key_here
```

#### Deploy to Cloud Platforms

**Heroku**:
1. Create a `Procfile`: `web: gunicorn app:app`
2. Set environment variables in Heroku dashboard
3. Deploy using Git

**Render/Railway**:
1. Connect your repository
2. Set environment variables
3. Deploy automatically

## Error Handling

The application includes comprehensive error handling for:
- Invalid channel names/IDs
- API rate limits exceeded
- Network connectivity issues
- Missing API keys
- Disabled comments on videos
- Private or deleted channels

## Features in Detail

### Sentiment Analysis
- Uses VADER for natural language processing optimized for social media
- Analyzes comment polarity with compound scores (-1 to 1 scale)
- Handles social media language features:
  - **Emojis and Emoticons**: 😍😡👍😐
  - **Capitalization**: ALL CAPS = more intense sentiment
  - **Punctuation**: Multiple punctuation for emphasis (!!!, ???)
  - **Slang and Abbreviations**: OMG, LOL, etc.
- Categorizes sentiments with thresholds:
  - Positive: ≥ 0.05
  - Negative: ≤ -0.05
  - Neutral: -0.05 to 0.05
- Provides intensity scores for each sentiment category

### Responsive Design
- Mobile-first approach
- Responsive grid layouts
- Interactive charts and visualizations
- Progressive enhancement

## Troubleshooting

### Common Issues

1. **API Key Not Working**
   - Verify the API key is correct
   - Check if YouTube Data API v3 is enabled
   - Ensure API key restrictions allow your domain/IP

2. **Channel Not Found**
   - Verify the channel name is correct
   - Try using the channel ID instead
   - Check if the channel is public

3. **Sentiment Analysis Not Working**
   - Ensure TextBlob is installed correctly
   - Check if comments are enabled on videos
   - Verify internet connection for comment fetching

4. **Import Errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check if virtual environment is activated

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review the error messages in the browser console
3. Verify API key configuration
4. Check Google Cloud Console for API usage and errors

## Acknowledgments

- Google YouTube Data API v3 for providing channel data
- TextBlob for sentiment analysis capabilities
- Chart.js for interactive visualizations
- Font Awesome for icons and visual elements
