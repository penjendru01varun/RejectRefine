import os
import re
import hashlib
from typing import Dict, Tuple, Optional
from pathlib import Path
import logging
import pdfplumber
import io
from docx import Document
from config import Config

# Setup logging
logging.basicConfig(level=Config.LOG_LEVEL, format=Config.LOG_FORMAT)
logger = logging.getLogger(__name__)

class FileProcessingError(Exception):
    """Custom exception for file processing errors"""
    pass

class FileProcessor:
    """Handles all file operations - extraction, anonymization"""
    
    def __init__(self):
        self.temp_dir = Config.TEMP_DIR
        
    def extract_text(self, file) -> str:
        """Extract text from file-like object or path"""
        # If it's a Streamlit UploadedFile, it has a 'name' attribute
        filename = getattr(file, "name", str(file))
        extension = os.path.splitext(filename)[1].lower()
        
        try:
            if extension == '.pdf':
                return self._extract_pdf(file)
            elif extension == '.docx':
                return self._extract_docx(file)
            elif extension == '.txt':
                return self._extract_txt(file)
            else:
                raise FileProcessingError(f"Unsupported file type: {extension}")
        except Exception as e:
            logger.error(f"Extraction error for {filename}: {e}")
            raise FileProcessingError(f"Could not read {filename}: {str(e)}")

    def _extract_pdf(self, file) -> str:
        text = ""
        # pdfplumber can take file-like objects
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text

    def _extract_docx(self, file) -> str:
        # python-docx can take file-like objects
        doc = Document(file)
        return "\n".join([paragraph.text for paragraph in doc.paragraphs])

    def _extract_txt(self, file) -> str:
        # For Streamlit UploadedFile, use read() and decode
        if hasattr(file, "read"):
            content = file.read()
            if isinstance(content, bytes):
                return content.decode("utf-8")
            return content
        # For file path
        with open(file, 'r', encoding='utf-8') as f:
            return f.read()

    @staticmethod
    def anonymize_text(text: str) -> str:
        """Remove personally identifiable information"""
        if not text:
            return ""
            
        # Patterns to anonymize
        patterns = {
            'email': r'\b[\w\.-]+@[\w\.-]+\.\w+\b',
            'phone': r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',
            'address': r'\d{1,5}\s\w+\s\w+(\s\w+)?,\s\w+,\s\w{2}\s\d{5}',
            'linkedin': r'linkedin\.com/in/[\w-]+',
            'github': r'github\.com/[\w-]+'
        }
        
        # Replace each pattern with placeholder
        anonymized = text
        for key, pattern in patterns.items():
            anonymized = re.sub(pattern, f'[{key.upper()}]', anonymized)
        
        # Name Anonymization (Aggressive)
        anonymized = re.sub(r'\b[A-Z][a-z]+ [A-Z][a-z]+\b', '[CANDIDATE_NAME]', anonymized)
        
        return anonymized

    def process_app_files(self, jd_file, resume_file) -> Dict:
        """Convenience method for the main app flow"""
        return {
            'job_description': self.extract_text(jd_file),
            'resume': self.anonymize_text(self.extract_text(resume_file))
        }
