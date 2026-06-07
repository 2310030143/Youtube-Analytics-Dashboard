<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

# YouTube Channel Insights Dashboard - Copilot Instructions

This is a Flask web application that provides comprehensive YouTube channel analytics, playlist information, and sentiment analysis using the Google YouTube Data API v3.

## Project Context
- **Backend**: Flask (Python) with RESTful API endpoints
- **Frontend**: HTML5, CSS3, JavaScript (no frameworks, vanilla JS)
- **API Integration**: Google YouTube Data API v3
- **Sentiment Analysis**: TextBlob library
- **Visualization**: Chart.js for interactive charts

## Code Style Guidelines
- Use Python PEP 8 style guide for all Python code
- Use semantic HTML5 elements
- Follow BEM methodology for CSS class naming
- Use modern JavaScript (ES6+) features
- Implement comprehensive error handling
- Add docstrings to all Python functions
- Use meaningful variable names and comments

## Architecture Patterns
- Flask application with clear separation of concerns
- RESTful API design for backend endpoints
- Progressive enhancement for frontend features
- Responsive design for mobile compatibility
- Environment-based configuration management

## Key Features to Maintain
1. **Channel Analytics**: Complete channel statistics and information
2. **Playlist Listing**: All public playlists with metadata
3. **Sentiment Analysis**: Comment analysis on recent videos with visual charts
4. **Error Handling**: Comprehensive error handling for API failures
5. **Security**: Secure API key management via environment variables

## Dependencies
- Flask: Web framework
- Flask-CORS: Cross-origin resource sharing
- requests: HTTP requests for API calls
- python-dotenv: Environment variable management
- textblob: Natural language processing for sentiment analysis
- Chart.js: Frontend charting library (CDN)
- Font Awesome: Icon library (CDN)

## Development Notes
- API key must be stored in environment variables
- YouTube API has daily quota limits
- Sentiment analysis uses TextBlob's polarity scoring
- Charts are generated client-side using Chart.js
- Responsive design supports mobile and desktop views
