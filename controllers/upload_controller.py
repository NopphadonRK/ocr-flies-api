from fastapi import APIRouter, UploadFile, File, HTTPException
from services.file_validator import FileValidator
from services.temp_file_service import TempFileService
from services.ocr_service import OCRService
from utils.response_mapper import ResponseMapper

router = APIRouter()

file_validator = FileValidator()
temp_file_service = TempFileService()
ocr_service = OCRService()


@router.post("/ocr")
async def ocr_endpoint(file: UploadFile = File(...)):
    """
    OCR endpoint for processing images and PDFs
    
    - Accepts: image (jpg, png, bmp, webp) or PDF files
    - Max file size: 10MB
    - Returns: OCR results in JSON format
    """
    try:
        # Validate file
        file_validator.validate(file)
        
        # Read file content
        content = await file.read()
        
        # Process with temp file
        try:
            # Save to temp file
            temp_path = temp_file_service.save_temp_file(content, file.filename)
            
            # PaddleOCR handles both images and PDFs directly
            ocr_result = ocr_service.process(temp_path)
            
            is_pdf = file.filename.lower().endswith('.pdf')
            return ResponseMapper.success(ocr_result, is_pdf=is_pdf)
                
        finally:
            # Cleanup temp files
            temp_file_service.cleanup()
            
    except HTTPException:
        raise
    except Exception as e:
        return ResponseMapper.error(str(e))
