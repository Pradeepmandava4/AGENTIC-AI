#!/bin/bash

echo "🎓 Agentic AI Curriculum Designer"
echo "================================="
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo "✅ Python is installed"

# Check if requirements are installed
python3 -c "import streamlit, langchain, crewai, openai" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ Required packages are not installed"
    echo "Installing requirements..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install requirements"
        exit 1
    fi
fi

echo "✅ Required packages are installed"

# Check for API key
if [ -z "$OPENAI_API_KEY" ]; then
    echo "❌ OPENAI_API_KEY environment variable not set"
    echo "Please set your OpenAI API key:"
    echo "  export OPENAI_API_KEY=your_api_key_here"
    echo
    echo "Then run this script again."
    exit 1
fi

echo "✅ OpenAI API key is configured"

# Create directories
mkdir -p data output templates

echo "✅ Directory structure verified"
echo
echo "🚀 Starting the application..."
echo "The web interface will open in your browser at http://localhost:8501"
echo "Press Ctrl+C to stop the application"
echo

# Start the application
python3 -m streamlit run main.py



