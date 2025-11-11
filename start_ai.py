"""
One-Click Startup for Agentic AI Curriculum Designer
Automatically handles API setup and launches the application
"""
import os
import sys
import subprocess
from pathlib import Path

def check_api_keys():
    """Check if API keys are already set up"""
    openai_key_exists = os.path.exists("api_key.txt")
    google_key_exists = os.path.exists("google_api_key.txt")
    
    if openai_key_exists:
        with open("api_key.txt", "r", encoding="utf-8") as f:
            key = f.read().strip()
            if key and key.startswith("sk-"):
                os.environ["OPENAI_API_KEY"] = key
                return True, "OpenAI API key found and loaded"
    
    return False, "No valid API keys found"

def main():
    """Main startup function"""
    print("🎓 Agentic AI Curriculum Designer - One-Click Startup")
    print("=" * 55)
    print()
    
    # Check if API keys exist
    has_keys, message = check_api_keys()
    print(f"🔍 API Status: {message}")
    
    if not has_keys:
        print("\n🔧 API Setup Required")
        print("To enable full AI functionality, you need to set up API keys.")
        print()
        
        choice = input("Would you like to set up API keys now? (y/n): ").strip().lower()
        
        if choice in ['y', 'yes']:
            print("\n🚀 Starting API setup...")
            try:
                subprocess.run([sys.executable, "setup_api.py"], check=True)
                print("✅ API setup completed!")
            except subprocess.CalledProcessError:
                print("❌ API setup failed. You can run it manually later.")
            except FileNotFoundError:
                print("❌ setup_api.py not found. Please ensure all files are present.")
        else:
            print("⏭️ Skipping API setup. App will use simulated AI.")
    
    print("\n🚀 Starting Agentic AI Curriculum Designer...")
    print("The application will open in your browser.")
    print("Press Ctrl+C to stop the application.")
    print()
    
    try:
        # Start the auto-loading application
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "auto_app.py", 
            "--server.port", "8504", "--server.headless", "true"
        ])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure all files are in the same directory")
        print("2. Check that Python and Streamlit are installed")
        print("3. Try running: pip install streamlit")

if __name__ == "__main__":
    main()
