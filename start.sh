#!/bin/bash

# YouTube Analytics App - Start Script
echo "🚀 Starting YouTube Channel Insights Dashboard..."

# Activate virtual environment
source .venv/bin/activate

# Check if required packages are installed
python3 -c "import flask, requests, vaderSentiment" 2>/dev/null || {
    echo "❌ Missing dependencies. Installing..."
    pip install -r requirements.txt
}

# Check environment variables
if [ -z "$YOUTUBE_API_KEY" ]; then
    if [ -f .env ]; then
        echo "✅ Loading environment variables from .env"
        export $(cat .env | xargs)
    else
        echo "⚠️  Warning: No .env file found. API functionality may not work."
        echo "   Create a .env file with: YOUTUBE_API_KEY=your_key_here"
    fi
fi

# Start the application
echo "✅ Starting Flask server on http://localhost:5002"
python3 app.py
