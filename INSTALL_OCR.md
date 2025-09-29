# Installing OCR Dependencies for Resume ATS

## The Problem
OCR (Optical Character Recognition) requires two system-level dependencies:
1. **Poppler** - For converting PDF pages to images
2. **Tesseract** - For extracting text from images

## Quick Installation Guide

### Method 1: Using Conda (Easiest)
```bash
# Install both Poppler and Tesseract in one command
conda install -c conda-forge poppler tesseract

# Then install Python packages
pip install pytesseract pdf2image Pillow pdfplumber
```

### Method 2: Manual Windows Installation

#### Step 1: Install Poppler
1. Download Poppler for Windows: https://blog.alivate.com.au/poppler-windows/
2. Extract to `C:\Program Files\poppler` 
3. Add `C:\Program Files\poppler\Library\bin` to your PATH environment variable

#### Step 2: Install Tesseract
1. Download Tesseract: https://github.com/UB-Mannheim/tesseract/wiki
2. Install to default location: `C:\Program Files\Tesseract-OCR`
3. Add `C:\Program Files\Tesseract-OCR` to your PATH

#### Step 3: Install Python packages
```bash
pip install pytesseract pdf2image Pillow pdfplumber
```

### Method 3: Alternative - Use Chocolatey (Windows)
```powershell
# Install Chocolatey first, then:
choco install poppler tesseract

# Then install Python packages
pip install pytesseract pdf2image Pillow pdfplumber
```

## Testing OCR Installation

Run this test script to verify everything works:

```python
# Test OCR installation
try:
    from pdf2image import convert_from_path
    import pytesseract
    print("✅ OCR dependencies installed correctly!")
except Exception as e:
    print(f"❌ OCR setup issue: {e}")
```

## Alternative: Text Input Mode

If you don't want to install OCR dependencies, you can:
1. Copy text manually from your PDF resume
2. Paste it into the web interface text area
3. Still get accurate ATS scoring without OCR

The ATS scoring algorithm works the same whether text comes from OCR or manual input!