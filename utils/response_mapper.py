from typing import Any, Dict, List, Union

class ResponseMapper:
    """Map OCR results to standardized JSON response format"""
    
    @staticmethod
    def success(data: Union[List, Dict], is_pdf: bool = False) -> Dict[str, Any]:
        """
        Create success response
        
        Args:
            data: OCR result data
            is_pdf: Whether the source was a PDF (multiple pages)
            
        Returns:
            Standardized success response
        """
        return {
            "success": True,
            "data": {
                "is_pdf": is_pdf,
                "results": data
            },
            "error": None
        }
    
    @staticmethod
    def error(message: str) -> Dict[str, Any]:
        """
        Create error response
        
        Args:
            message: Error message
            
        Returns:
            Standardized error response
        """
        return {
            "success": False,
            "data": None,
            "error": message
        }
