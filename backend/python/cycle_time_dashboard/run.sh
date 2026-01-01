#!/bin/bash

# CycleFix AI Dashboard Launcher
# Usage: ./run.sh [--docker]

set -e

echo "🚀 CycleFix AI Dashboard Launcher"
echo "=================================="

# Check if Docker mode
if [ "$1" = "--docker" ]; then
    echo "📦 Starting in Docker mode..."

    # Check if docker-compose is available
    if ! command -v docker-compose &> /dev/null; then
        echo "❌ docker-compose not found. Please install Docker Compose."
        exit 1
    fi

    # Check if .env exists
    if [ ! -f .env ]; then
        echo "⚠️  .env file not found. Copying from .env.example..."
        cp .env.example .env
        echo "📝 Please edit .env with your configuration"
    fi

    # Build and run
    echo "🔨 Building Docker image..."
    docker-compose build

    echo "🚀 Starting container..."
    docker-compose up -d

    echo "✅ Dashboard is running!"
    echo "🌐 Open http://localhost:8501 in your browser"
    echo ""
    echo "📊 View logs: docker-compose logs -f"
    echo "🛑 Stop: docker-compose down"

else
    echo "🐍 Starting in local Python mode..."

    # Check if Python is available
    if ! command -v python3 &> /dev/null; then
        echo "❌ Python 3 not found. Please install Python 3.8+"
        exit 1
    fi

    # Check if virtual environment exists
    if [ ! -d "venv" ]; then
        echo "📦 Creating virtual environment..."
        python3 -m venv venv
    fi

    # Activate virtual environment
    echo "🔄 Activating virtual environment..."
    source venv/bin/activate

    # Install requirements
    echo "📥 Installing dependencies..."
    pip install -q -r requirements.txt

    # Run Streamlit
    echo "🚀 Starting dashboard..."
    echo "✅ Dashboard is running!"
    echo "🌐 Open http://localhost:8501 in your browser"
    echo ""
    streamlit run app.py
fi
