import io
import os
import tempfile
from typing import Union, List
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Try to import required libraries with fallback handling
try:
    import PyPDF2
    PYPDF2_AVAILABLE = True
except ImportError:
    PYPDF2_AVAILABLE = False
    logger.warning("PyPDF2 not available")

try:
    import pdfplumber
    PDFPLUMBER_AVAILABLE = True
except ImportError:
    PDFPLUMBER_AVAILABLE = False
    logger.warning("pdfplumber not available")

try:
    import pytesseract
    from PIL import Image
    PYTESSERACT_AVAILABLE = True
except ImportError:
    PYTESSERACT_AVAILABLE = False
    logger.warning("pytesseract or PIL not available")

try:
    from pdf2image import convert_from_bytes, convert_from_path
    PDF2IMAGE_AVAILABLE = True
except ImportError:
    PDF2IMAGE_AVAILABLE = False
    logger.warning("pdf2image not available - OCR with images won't work")

class PDFProcessor:
    """
    A class to handle PDF text extraction using multiple methods:
    1. Direct text extraction (for text-based PDFs)
    2. Basic OCR fallback (when available)
    """
    
    def __init__(self):
        """Initialize the PDF processor"""
        self.check_dependencies()
        if PYTESSERACT_AVAILABLE:
            self.setup_tesseract()
    
    def check_dependencies(self):
        """Check which dependencies are available"""
        logger.info("Checking PDF processing dependencies:")
        logger.info(f"PyPDF2: {'✓' if PYPDF2_AVAILABLE else '✗'}")
        logger.info(f"pdfplumber: {'✓' if PDFPLUMBER_AVAILABLE else '✗'}")
        logger.info(f"pytesseract: {'✓' if PYTESSERACT_AVAILABLE else '✗'}")
        logger.info(f"pdf2image: {'✓' if PDF2IMAGE_AVAILABLE else '✗'}")
        
        if not (PYPDF2_AVAILABLE or PDFPLUMBER_AVAILABLE):
            raise ImportError("Neither PyPDF2 nor pdfplumber is available. Install at least one PDF processing library.")
    
    def setup_tesseract(self):
        """Setup Tesseract OCR path if needed"""
        if not PYTESSERACT_AVAILABLE:
            return
            
        # Common Tesseract paths on different systems
        tesseract_paths = [
            r'C:\Program Files\Tesseract-OCR\tesseract.exe',
            r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
            '/usr/bin/tesseract',
            '/usr/local/bin/tesseract'
        ]
        
        for path in tesseract_paths:
            if os.path.exists(path):
                pytesseract.pytesseract.tesseract_cmd = path
                logger.info(f"Tesseract found at: {path}")
                return
        
        logger.warning("Tesseract not found in common paths. OCR may not work.")
    
    def extract_text_from_pdf(self, pdf_content: bytes, filename: str = "resume.pdf") -> str:
        """
        Extract text from PDF using available methods
        
        Args:
            pdf_content (bytes): PDF file content as bytes
            filename (str): Original filename for logging
            
        Returns:
            str: Extracted text from PDF
        """
        text = ""
        
        try:
            # Method 1: Try direct text extraction first (faster and more reliable)
            text = self._extract_text_direct(pdf_content)
            
            if text and len(text.strip()) > 75:  # If we got substantial text
                logger.info(f"Successfully extracted text directly from {filename}")
                print("print1 :",text)
                return text
            
            # Method 2: If direct extraction failed, try OCR only if available
            if PDF2IMAGE_AVAILABLE and PYTESSERACT_AVAILABLE:
                logger.info(f"Direct extraction gave minimal text, trying OCR for {filename}")
                text = self._extract_text_ocr(pdf_content)
                
                if text and len(text.strip()) > 10:
                    logger.info(f"Successfully extracted text using OCR from {filename}")
                    print("print2 :",text)
                    return text
                
            else:
                logger.warning("OCR not available. Install pdf2image, pytesseract, and Poppler for OCR support.")
            
        except Exception as e:
            logger.error(f"Error extracting text from {filename}: {str(e)}")
            
            # If all else fails, return any text we managed to extract
            if text and text.strip():
                logger.info(f"Returning partial text extraction from {filename}")
                return text
            
            raise Exception(f"Failed to extract text from PDF: {str(e)}")
        
        if not text or len(text.strip()) < 10:
            raise Exception("No meaningful text could be extracted from the PDF. The file might be a scanned document requiring OCR.")
        
        return text
    
    def _extract_text_direct(self, pdf_content: bytes) -> str:
        """
        Extract text directly from PDF (for text-based PDFs)
        
        Args:
            pdf_content (bytes): PDF file content
            
        Returns:
            str: Extracted text
        """
        text = ""
        
        try:
            # Method 1: Using pdfplumber if available (better for complex layouts)
            if PDFPLUMBER_AVAILABLE:
                try:
                    with pdfplumber.open(io.BytesIO(pdf_content)) as pdf:
                        for page_num, page in enumerate(pdf.pages):
                            page_text = page.extract_text()
                            if page_text:
                                text += f"--- Page {page_num + 1} ---\n{page_text}\n"
                    
                    if text.strip():
                        logger.info("Text extracted successfully using pdfplumber")
                        return text
                except Exception as e:
                    logger.warning(f"pdfplumber extraction failed: {str(e)}")
            
            # Method 2: Fallback to PyPDF2 if available
            if PYPDF2_AVAILABLE:
                try:
                    pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_content))
                    for page_num, page in enumerate(pdf_reader.pages):
                        page_text = page.extract_text()
                        if page_text:
                            text += f"--- Page {page_num + 1} ---\n{page_text}\n"
                    
                    if text.strip():
                        logger.info("Text extracted successfully using PyPDF2")
                        return text
                except Exception as e:
                    logger.warning(f"PyPDF2 extraction failed: {str(e)}")
                    
        except Exception as e:
            logger.error(f"Direct text extraction failed: {str(e)}")
        
        return text
    
    def _extract_text_ocr(self, pdf_content: bytes) -> str:
        """
        Extract text using OCR (for scanned PDFs) with better error handling
        
        Args:
            pdf_content (bytes): PDF file content
            
        Returns:
            str: Extracted text using OCR
        """
        if not PDF2IMAGE_AVAILABLE or not PYTESSERACT_AVAILABLE:
            missing_deps = []
            if not PDF2IMAGE_AVAILABLE:
                missing_deps.append("pdf2image")
            if not PYTESSERACT_AVAILABLE:
                missing_deps.append("pytesseract")
            
            raise Exception(f"OCR dependencies missing: {', '.join(missing_deps)}. "
                          f"Install with: pip install {' '.join(missing_deps)}")
        
        text = ""
        
        try:
            logger.info("Converting PDF pages to images for OCR...")
            # Convert PDF pages to images
            images = convert_from_bytes(pdf_content, dpi=200)
            logger.info(f"Successfully converted {len(images)} pages to images")
            
            for i, image in enumerate(images):
                try:
                    logger.info(f"Processing page {i+1} with OCR...")
                    # Use OCR to extract text from each page
                    page_text = pytesseract.image_to_string(image, lang='eng')
                    if page_text.strip():
                        text += f"--- Page {i+1} (OCR) ---\n{page_text}\n"
                        logger.info(f"✅ Extracted {len(page_text)} characters from page {i+1}")
                    else:
                        logger.warning(f"⚠️  No text found on page {i+1}")
                        
                except Exception as e:
                    logger.warning(f"❌ OCR failed for page {i+1}: {str(e)}")
                    continue
                    
        except Exception as e:
            error_msg = str(e).lower()
            logger.error(f"OCR processing failed: {str(e)}")
            
            # Provide specific helpful error messages
            if "poppler" in error_msg or "unable to get page count" in error_msg:
                raise Exception(
                    "❌ Poppler not found! OCR requires Poppler for PDF processing.\n"
                    "📥 Download Poppler: https://blog.alivate.com.au/poppler-windows/\n" 
                    "⚙️  Add to PATH or try manual text input as alternative."
                )
            elif "tesseract" in error_msg:
                raise Exception(
                    "❌ Tesseract OCR not found!\n"
                    "📥 Download Tesseract: https://github.com/UB-Mannheim/tesseract/wiki\n"
                    "⚙️  Install to default location or try manual text input."
                )
            else:
                raise Exception(f"❌ OCR processing failed: {str(e)}\n"
                              f"💡 Try copying and pasting text manually as an alternative.")
        
        if not text.strip():
            raise Exception(
                "⚠️  OCR completed but no text was found.\n" 
                "💡 The PDF may contain only images or poor quality scans.\n"
                "🔄 Try manual text input as an alternative."
            )
        
        return text
    
    def validate_pdf(self, pdf_content: bytes) -> bool:
        """
        Validate if the content is a valid PDF
        
        Args:
            pdf_content (bytes): PDF file content
            
        Returns:
            bool: True if valid PDF, False otherwise
        """
        try:
            # Check PDF signature
            if not pdf_content.startswith(b'%PDF-'):
                return False
            
            # Try to read with available libraries
            if PYPDF2_AVAILABLE:
                PyPDF2.PdfReader(io.BytesIO(pdf_content))
                return True
            elif PDFPLUMBER_AVAILABLE:
                with pdfplumber.open(io.BytesIO(pdf_content)) as pdf:
                    return len(pdf.pages) > 0
            
            return False
        except:
            return False
    
    def get_pdf_info(self, pdf_content: bytes) -> dict:
        """
        Get basic information about the PDF
        
        Args:
            pdf_content (bytes): PDF file content
            
        Returns:
            dict: PDF information
        """
        try:
            if PYPDF2_AVAILABLE:
                pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_content))
                
                info = {
                    'num_pages': len(pdf_reader.pages),
                    'title': pdf_reader.metadata.get('/Title', 'Unknown') if pdf_reader.metadata else 'Unknown',
                    'author': pdf_reader.metadata.get('/Author', 'Unknown') if pdf_reader.metadata else 'Unknown',
                    'encrypted': pdf_reader.is_encrypted,
                    'extraction_method': 'PyPDF2'
                }
                
                return info
            elif PDFPLUMBER_AVAILABLE:
                with pdfplumber.open(io.BytesIO(pdf_content)) as pdf:
                    info = {
                        'num_pages': len(pdf.pages),
                        'title': 'Unknown',
                        'author': 'Unknown', 
                        'encrypted': False,
                        'extraction_method': 'pdfplumber'
                    }
                    return info
            else:
                return {'error': 'No PDF processing libraries available'}
            
        except Exception as e:
            logger.error(f"Error getting PDF info: {str(e)}")
            return {'error': str(e)}

def extract_text_from_pdf_file(pdf_content: bytes, filename: str = "resume.pdf") -> str:
    """
    Convenience function to extract text from PDF
    
    Args:
        pdf_content (bytes): PDF file content as bytes
        filename (str): Original filename
        
    Returns:
        str: Extracted text
    """
    processor = PDFProcessor()
    return processor.extract_text_from_pdf(pdf_content, filename)

if __name__ == "__main__":
    # Test the PDF processor
    processor = PDFProcessor()
    print("PDF Processor initialized successfully!")
    print("Ready to process PDF files with OCR support.")