import os
import sys
from typing import Optional
import PyPDF2
import docx
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
from config.config import ALLOWED_EXTENSIONS, MAX_FILE_SIZE

class FileProcessor:
    def __init__(self):
        pass
    
    def is_valid_file(self, filename: str, file_size: int) -> tuple[bool, str]:
        try:
            if file_size > MAX_FILE_SIZE:
                return False, "File too large (max 10MB)"
            
            extension = os.path.splitext(filename)[1].lower()
            if extension not in ALLOWED_EXTENSIONS:
                return False, f"File type not supported. Allowed: {', '.join(ALLOWED_EXTENSIONS)}"
            
            return True, "Valid file"
        except Exception as e:
            return False, f"Error validating file: {str(e)}"
    
    def extract_text_from_txt(self, file_content: bytes) -> str:
        try:
            return file_content.decode('utf-8')
        except Exception as e:
            raise RuntimeError(f"Failed to extract text from TXT: {str(e)}")
    
    def extract_text_from_pdf(self, file_content: bytes) -> str:
        try:
            import io
            pdf_file = io.BytesIO(file_content)
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            
            return text
        except Exception as e:
            raise RuntimeError(f"Failed to extract text from PDF: {str(e)}")
    
    def extract_text_from_docx(self, file_content: bytes) -> str:
        try:
            import io
            doc_file = io.BytesIO(file_content)
            doc = docx.Document(doc_file)
            
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            
            return text
        except Exception as e:
            raise RuntimeError(f"Failed to extract text from DOCX: {str(e)}")
    
    def extract_text_from_md(self, file_content: bytes) -> str:
        try:
            return file_content.decode('utf-8')
        except Exception as e:
            raise RuntimeError(f"Failed to extract text from MD: {str(e)}")
    
    def process_file(self, filename: str, file_content: bytes) -> Optional[str]:
        try:
            extension = os.path.splitext(filename)[1].lower()
            
            if extension == '.txt':
                return self.extract_text_from_txt(file_content)
            elif extension == '.pdf':
                return self.extract_text_from_pdf(file_content)
            elif extension == '.docx':
                return self.extract_text_from_docx(file_content)
            elif extension == '.md':
                return self.extract_text_from_md(file_content)
            else:
                raise ValueError(f"Unsupported file type: {extension}")
                
        except Exception as e:
            raise RuntimeError(f"Failed to process file {filename}: {str(e)}")

def get_file_processor():
    return FileProcessor()