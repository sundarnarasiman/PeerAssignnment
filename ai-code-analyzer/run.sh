#!/bin/bash

echo "🚀 Starting Sakila Migration Analyzer..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -q -r requirements.txt

# Check for .env file
if [ ! -f ".env" ]; then
    echo "⚠️  No .env file found. Creating from example..."
    cp .env.example .env
    echo "❗ Please edit .env file and add your ANTHROPIC_API_KEY"
    exit 1
fi

# Run the analyzer
echo "🤖 Running analyzer..."
python src/main.py

echo "✅ Done! Check the reports/ directory for output."
