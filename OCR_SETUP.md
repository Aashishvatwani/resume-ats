# OCR Setup Guide

This guide will help you set up OCR capabilities for the ATS predictor.

## Required Components

### 1. Python Libraries (Already Installed)
- ✅ pytesseract
- ✅ Pillow
- ✅ pdf2image

### 2. System Dependencies (Need to Install)

#### Tesseract OCR Engine
Download and install Tesseract OCR from: https://github.com/tesseract-ocr/tesseract

**Windows:**
1. Download from: https://github.com/UB-Mannheim/tesseract/wiki
2. Install to default location: `C:\Program Files\Tesseract-OCR\`
3. The application will automatically detect it

#### Poppler (Required for pdf2image)
**Windows:**
1. Download Poppler for Windows from: https://blog.alivate.com.au/poppler-windows/
2. Extract to a folder (e.g., `C:\poppler-0.68.0\`)
3. Add the `bin` folder to your PATH:
   - Open System Properties → Advanced → Environment Variables
   - Add `C:\poppler-0.68.0\bin` to PATH
   - Restart your terminal/VS Code

**Alternative: Use Conda**
```bash
conda install -c conda-forge poppler
```

## Testing OCR Setup

Run the test file to check if OCR is working:
```bash
python test_ocr_config.py
```

## Fallback Mode

If OCR dependencies are not available, the application will still work with:
- Text-based PDFs (direct text extraction)
- Manual text input

## Troubleshooting

### Common Issues:

1. **"Tesseract not found"**
   - Install Tesseract from the link above
   - Make sure it's in the default location

2. **"poppler not found"**
   - Install Poppler and add to PATH
   - Or use conda to install

3. **"No text extracted"**
   - The PDF might be a scanned image
   - OCR setup is required for scanned documents
   - Try with a text-based PDF first

### Manual Text Input

If OCR setup fails, you can still use the application by:
1. Converting PDF to text manually
2. Copying and pasting the text into the job description and resume fields