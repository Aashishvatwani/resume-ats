"""
ATS Predictor - Resume and Job Description Matching System with OCR Support
"""

__version__ = "2.0.0"
__author__ = "Your Name"

from .extract_text import clean_text
from .similarity import calculate_similarity_score, find_missing_keywords
from .pdf_processor import extract_text_from_pdf_file, PDFProcessor

__all__ = [
    'clean_text', 
    'calculate_similarity_score', 
    'find_missing_keywords',
    'extract_text_from_pdf_file',
    'PDFProcessor'
]