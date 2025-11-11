"""
Startup script for the Agentic AI Curriculum Designer
"""
import os
import sys
import subprocess
from pathlib import Path


def check_requirements():
    """Check if all requirements are installed"""
    try:
        import streamlit
        import langchain
        import crewai
        import openai
        print("✅ All required packages are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing required package: {e}")
        print("Please run: pip install -r requirements.txt")
        return False


def check_api_key():
    """Check if OpenAI API key is set"""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ OPENAI_API_KEY environment variable not set")
        print("Please set your OpenAI API key:")
        print("  Windows: set OPENAI_API_KEY=your_api_key_here")
        print("  Linux/Mac: export OPENAI_API_KEY=your_api_key_here")
        return False
    else:
        print("✅ OpenAI API key is configured")
        return True


def create_directories():
    """Create necessary directories if they don't exist"""
    directories = ["data", "output", "templates"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
    print("✅ Directory structure verified")


def main():
    """Main startup function"""
    print("🎓 Agentic AI Curriculum Designer")
    print("=" * 40)
    print()
    
    # Check requirements
    if not check_requirements():
        return
    
    # Check API key
    if not check_api_key():
        return
    
    # Create directories
    create_directories()
    
    print()
    print("🚀 Starting the application...")
    print("The web interface will open in your browser at http://localhost:8501")
    print("Press Ctrl+C to stop the application")
    print()
    
    try:
        # Start Streamlit application
        subprocess.run([sys.executable, "-m", "streamlit", "run", "main.py"])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error starting application: {e}")


if __name__ == "__main__":
    main()



