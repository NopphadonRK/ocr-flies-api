import os
import tempfile
import uuid
from typing import List

class TempFileService:
    """Service for managing temporary files with auto-cleanup"""
    
    def __init__(self):
        self.temp_files: List[str] = []
        self.temp_dir = tempfile.gettempdir()
    
    def save_temp_file(self, content: bytes, filename: str) -> str:
        """
        Save content to a temporary file
        Returns the path to the temp file
        """
        # Generate unique filename
        ext = '.' + filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
        unique_name = f"{uuid.uuid4()}{ext}"
        temp_path = os.path.join(self.temp_dir, unique_name)
        
        # Write content to temp file
        with open(temp_path, 'wb') as f:
            f.write(content)
        
        self.temp_files.append(temp_path)
        return temp_path
    
    def cleanup(self) -> None:
        """Remove all temporary files"""
        for file_path in self.temp_files:
            try:
                if os.path.exists(file_path):
                    os.remove(file_path)
            except Exception:
                pass  # Ignore cleanup errors
        
        self.temp_files.clear()
