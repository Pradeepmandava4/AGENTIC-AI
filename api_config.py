"""
API Configuration for OpenAI
Set your API key here for full AI functionality
"""
import os

# Set your OpenAI API key here
# Replace 'your_actual_openai_api_key_here' with your real API key
OPENAI_API_KEY = "sk-your-actual-api-key-here"

# Set the environment variable
os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY

print(f"✅ OpenAI API Key set: {OPENAI_API_KEY[:10]}..." if OPENAI_API_KEY != "your_actual_openai_api_key_here" else "❌ Please set your actual API key")

