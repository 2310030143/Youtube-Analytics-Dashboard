#!/usr/bin/env python3
"""
Production starter for YouTube Analytics App
Run this instead of app.py for better background execution
"""

from app import app
import os

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5002))
    # Run without debug mode for production/background use
    app.run(host='0.0.0.0', port=port, debug=False)
