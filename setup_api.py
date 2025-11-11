"""
Complete API Setup for Agentic AI Curriculum Designer
This script will help you set up all APIs automatically
"""
import os
import sys

def setup_openai_api():
    """Setup OpenAI API key"""
    print("🔑 Setting up OpenAI API Key...")
    
    # Check if API key is already set
    current_key = os.getenv("OPENAI_API_KEY")
    if current_key and current_key != "your_actual_openai_api_key_here":
        print(f"✅ OpenAI API Key already set: {current_key[:10]}...")
        return True
    
    # Get API key from user
    print("\n📋 To get your OpenAI API key:")
    print("1. Go to: https://platform.openai.com/api-keys")
    print("2. Sign in to your OpenAI account")
    print("3. Click 'Create new secret key'")
    print("4. Copy the key (starts with 'sk-')")
    print()
    
    api_key = input("Enter your OpenAI API key (or press Enter to skip): ").strip()
    
    if api_key and api_key.startswith("sk-"):
        # Set environment variable
        os.environ["OPENAI_API_KEY"] = api_key
        
        # Save to file for persistence
        with open("api_key.txt", "w", encoding="utf-8") as f:
            f.write(api_key)
        
        print(f"✅ OpenAI API Key set successfully: {api_key[:10]}...")
        return True
    else:
        print("❌ Invalid API key or skipped. App will use simulated AI.")
        return False

def setup_google_api():
    """Setup Google API key (optional)"""
    print("\n🔍 Setting up Google API Key (Optional)...")
    
    current_key = os.getenv("GOOGLE_API_KEY")
    if current_key:
        print(f"✅ Google API Key already set: {current_key[:10]}...")
        return True
    
    print("\n📋 To get your Google API key (optional):")
    print("1. Go to: https://console.cloud.google.com/")
    print("2. Create a new project or select existing")
    print("3. Enable Custom Search API")
    print("4. Create credentials (API key)")
    print()
    
    api_key = input("Enter your Google API key (or press Enter to skip): ").strip()
    
    if api_key:
        os.environ["GOOGLE_API_KEY"] = api_key
        with open("google_api_key.txt", "w", encoding="utf-8") as f:
            f.write(api_key)
        print(f"✅ Google API Key set successfully: {api_key[:10]}...")
        return True
    else:
        print("⏭️ Google API Key skipped. Enhanced search features will be limited.")
        return False

def load_saved_keys():
    """Load API keys from saved files"""
    print("🔄 Loading saved API keys...")
    
    # Load OpenAI key
    if os.path.exists("api_key.txt"):
        with open("api_key.txt", "r", encoding="utf-8") as f:
            key = f.read().strip()
            if key and key.startswith("sk-"):
                os.environ["OPENAI_API_KEY"] = key
                print(f"✅ Loaded OpenAI API Key: {key[:10]}...")
    
    # Load Google key
    if os.path.exists("google_api_key.txt"):
        with open("google_api_key.txt", "r", encoding="utf-8") as f:
            key = f.read().strip()
            if key:
                os.environ["GOOGLE_API_KEY"] = key
                print(f"✅ Loaded Google API Key: {key[:10]}...")

def create_env_file():
    """Create .env file with all API keys"""
    print("\n📄 Creating .env file...")
    
    env_content = []
    
    if os.getenv("OPENAI_API_KEY"):
        env_content.append(f"OPENAI_API_KEY={os.getenv('OPENAI_API_KEY')}")
    
    if os.getenv("GOOGLE_API_KEY"):
        env_content.append(f"GOOGLE_API_KEY={os.getenv('GOOGLE_API_KEY')}")
    
    if env_content:
        with open(".env", "w", encoding="utf-8") as f:
            f.write("\n".join(env_content))
        print("✅ .env file created with API keys")
    else:
        print("⚠️ No API keys to save to .env file")

def show_status():
    """Show current API status"""
    print("\n📊 Current API Status:")
    print("=" * 40)
    
    openai_key = os.getenv("OPENAI_API_KEY")
    google_key = os.getenv("GOOGLE_API_KEY")
    
    print(f"OpenAI API: {'✅ Connected' if openai_key and openai_key.startswith('sk-') else '❌ Not Set'}")
    print(f"Google API: {'✅ Connected' if google_key else '❌ Not Set'}")
    
    if openai_key and openai_key.startswith("sk-"):
        print(f"OpenAI Key: {openai_key[:10]}...")
    
    if google_key:
        print(f"Google Key: {google_key[:10]}...")

def main():
    """Main setup function"""
    print("🎓 Agentic AI Curriculum Designer - API Setup")
    print("=" * 50)
    
    # Load existing keys first
    load_saved_keys()
    
    # Show current status
    show_status()
    
    # Setup APIs
    print("\n🔧 API Setup Options:")
    print("1. Setup OpenAI API (Required for full AI functionality)")
    print("2. Setup Google API (Optional for enhanced search)")
    print("3. Skip setup (Use simulated AI)")
    print("4. Show current status")
    print("5. Exit")
    
    while True:
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            setup_openai_api()
            show_status()
        elif choice == "2":
            setup_google_api()
            show_status()
        elif choice == "3":
            print("⏭️ Skipping API setup. App will use simulated AI.")
            break
        elif choice == "4":
            show_status()
        elif choice == "5":
            break
        else:
            print("❌ Invalid choice. Please enter 1-5.")
    
    # Create .env file
    create_env_file()
    
    print("\n🎉 Setup complete!")
    print("\n🚀 To run the application:")
    print("python -m streamlit run full_app.py --server.port 8503")
    
    # Show final status
    show_status()

if __name__ == "__main__":
    main()
