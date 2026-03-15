import os
from dataclasses import dataclass
from pathlib import Path
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

@dataclass
class Config:
    """System configuration"""
    
    # LLM Provider: "openai" or "gemini"
    LLM_PROVIDER = "gemini"  # Using Gemini as primary
    
    # API Keys (set in environment variables for security)
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY", "")
    
    # Model Settings — 'gemini-1.5-flash' is the recommended model name
    OPENAI_MODEL = "gpt-4-turbo-preview"
    GEMINI_MODEL = "gemini-1.5-flash" 
    GEMINI_FLASH_MODEL = "gemini-1.5-flash"
    
    # Generation Settings
    TEMPERATURE = 0.3
    MAX_TOKENS = 4000
    
    # File Settings
    ALLOWED_EXTENSIONS = {'.pdf', '.docx', '.txt'}
    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
    MAX_TEXT_LENGTH = 50000
    
    # Paths
    BASE_DIR = Path(__file__).parent
    OUTPUT_DIR = BASE_DIR / "outputs"
    TEMP_DIR = BASE_DIR / "temp_uploads"
    LOG_DIR = BASE_DIR / "logs"
    
    # Create directories
    for dir_path in [OUTPUT_DIR, TEMP_DIR, LOG_DIR]:
        dir_path.mkdir(exist_ok=True)
    
    # Logging
    LOG_LEVEL = "INFO"
    LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

def init_llm():
    """Initialize the selected LLM"""
    if Config.LLM_PROVIDER == "openai":
        import openai
        openai.api_key = Config.OPENAI_API_KEY
        return openai
    else:
        genai.configure(api_key=Config.GEMINI_API_KEY)
        return genai
