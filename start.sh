#!/bin/bash

echo "🔐 Starting Password Hasher Web Application..."
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created!"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "📦 Installing/updating dependencies..."
pip install -r requirements.txt

echo ""
echo "🚀 Starting the web server..."
echo "📍 Local access: http://localhost:5001"

# Get IP address (macOS compatible)
if command -v ifconfig &> /dev/null; then
    IP=$(ifconfig | grep "inet " | grep -v 127.0.0.1 | awk '{print $2}' | head -n 1)
    if [ ! -z "$IP" ]; then
        echo "🌐 Network access: http://$IP:5001"
    fi
else
    echo "🌐 Network access: Check your IP address manually"
fi

echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Start the Flask application
python app.py
