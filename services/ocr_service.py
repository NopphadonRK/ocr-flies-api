from paddleocr import PaddleOCR
from typing import Any, Dict

class OCRService:
    """OCR processing service using PaddleOCR"""
    
    _instance = None
    _ocr = None
    
    def __new__(cls):
        """Singleton pattern to reuse PaddleOCR instance"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._ocr = PaddleOCR(
                lang='th',
                use_doc_orientation_classify=False,
                use_doc_unwarping=False,
                use_textline_orientation=False
            )
        return cls._instance
    
    def process(self, image_path: str) -> Dict[str, Any]:
        """
        Process image and return OCR results
        
        Args:
            image_path: Path to the image file
            
        Returns:
            OCR results as dictionary using res.json
        """
        result = self._ocr.predict(input=image_path)
        
        # Collect JSON results from each result object
        ocr_data = []
        for res in result:
            ocr_data.append(res.json)
        
        return ocr_data
