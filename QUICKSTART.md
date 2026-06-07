# Quick Start Guide - YouTube Channel Insights Dashboard

## 🚀 Getting Started in 5 Minutes

### Step 1: Get Your YouTube API Key (2 minutes)
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable "YouTube Data API v3" from the Library
4. Create credentials → API key
5. Copy the API key

### Step 2: Configure the Application (1 minute)
1. Open the `.env` file in the project root
2. Replace `your_youtube_api_key_here` with your actual API key:
   ```
   YOUTUBE_API_KEY=AIzaSyC-your-actual-api-key-here
   ```

### Step 3: Run the Application (1 minute)
1. Open terminal in the project folder
2. Run: `python app.py`
3. Open browser and go to: `http://localhost:5000`

### Step 4: Test the Dashboard (1 minute)
1. Enter a channel name (e.g., "NASA", "TechCrunch")
2. Click "Analyze Channel"
3. View the comprehensive analytics dashboard!

## 📋 What You'll See

### Channel Analytics
- Subscriber count, total views, video count
- Channel creation date and description
- Professional statistics dashboard

### Playlists
- All public playlists from the channel
- Playlist descriptions and video counts
- Direct links to YouTube playlists

### Sentiment Analysis
- Analysis of recent 5 videos
- Comment sentiment breakdown (Positive/Neutral/Negative)
- Interactive charts and sample comments
- Percentage breakdown with visual representation

## 🛠️ Features

- **Real-time Analysis**: Live data from YouTube API
- **Responsive Design**: Works on desktop and mobile
- **Interactive Charts**: Powered by Chart.js
- **Comprehensive Error Handling**: User-friendly error messages
- **Fast Performance**: Optimized API calls and caching

## 📊 Example Channels to Try

Try these popular channels to see the dashboard in action:
- **NASA** - Space and science content
- **TechCrunch** - Technology news
- **National Geographic** - Nature and wildlife
- **Kurzgesagt** - Educational animations
- **Veritasium** - Science education

## 🔧 Troubleshooting

### Common Issues:
1. **"Channel not found"** - Check spelling or try the channel ID
2. **"API key error"** - Verify your API key is correct and API is enabled
3. **"Comments disabled"** - Some videos have comments disabled (normal)
4. **"Rate limit exceeded"** - Wait a few minutes and try again

### Need Help?
- Check the full README.md for detailed instructions
- Run `python test_app.py` to verify setup
- Run `python setup.py` for setup checks

## 🎯 Next Steps

After testing the dashboard:
1. **Customize**: Modify the CSS for your preferred styling
2. **Deploy**: Use Heroku, Render, or any cloud platform
3. **Extend**: Add more YouTube API features
4. **Share**: Show off your analytics dashboard!

---

**Ready to analyze YouTube channels? Start with Step 1 above!** 🚀
