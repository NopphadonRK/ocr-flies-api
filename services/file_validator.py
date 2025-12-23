from fastapi import UploadFile, HTTPException

class FileValidator:
    """Validate uploaded files for type and size"""
    
    ALLOWED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.bmp', '.webp', '.pdf'}
    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
    
    def validate(self, file: UploadFile) -> None:
        """
        Validate file type and size
        Raises HTTPException if validation fails
        """
        self._validate_extension(file.filename)
        self._validate_content_type(file.content_type)
    
    def _validate_extension(self, filename: str) -> None:
        """Check if file extension is allowed"""
        if not filename:
            raise HTTPException(
                status_code=400,
                detail="Filename is required"
            )
        
        ext = '.' + filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
        
        if ext not in self.ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail=f"File type not allowed. Allowed types: {', '.join(self.ALLOWED_EXTENSIONS)}"
            )
    
    def _validate_content_type(self, content_type: str) -> None:
        """Check if content type is valid"""
        allowed_content_types = {
            'image/jpeg',
            'image/png',
            'image/bmp',
            'image/webp',
            'application/pdf'
        }
        
        if content_type and content_type not in allowed_content_types:
            raise HTTPException(
                status_code=400,
                detail=f"Content type '{content_type}' not allowed"
            )
    
    def validate_size(self, content: bytes) -> None:
        """Check if file size is within limit"""
        if len(content) > self.MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail=f"File too large. Maximum size: {self.MAX_FILE_SIZE // (1024*1024)}MB"
            )
