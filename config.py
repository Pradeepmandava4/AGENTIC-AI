"""
Configuration settings for the Agentic AI Curriculum Designer
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration class"""
    
    # API Keys
    # Strip whitespace/newlines to avoid "Illegal header value" errors
    OPENAI_API_KEY = (os.getenv("OPENAI_API_KEY") or "").strip()
    OPENAI_ORG_ID = (os.getenv("OPENAI_ORG_ID") or "").strip()
    OPENAI_PROJECT = (os.getenv("OPENAI_PROJECT") or "").strip()
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
    GOOGLE_CSE_ID = os.getenv("GOOGLE_CSE_ID", "")
    
    # Application Settings
    APP_NAME = "Agentic AI Curriculum Designer"
    DEBUG = os.getenv("DEBUG", "True").lower() == "true"
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    # Model Settings
    DEFAULT_MODEL = "gpt-4-turbo-preview"
    TEMPERATURE = 0.7
    MAX_TOKENS = 4000
    
    # File Paths
    DATA_DIR = "data"
    OUTPUT_DIR = "output"
    TEMPLATES_DIR = "templates"
    
    # Agent Settings
    MAX_ITERATIONS = 5
    COLLABORATION_TIMEOUT = 300  # 5 minutes
    
    @classmethod
    def validate_config(cls):
        """Validate that required configuration is present"""
        if not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is required. Please set it in your environment variables.")
        return True



