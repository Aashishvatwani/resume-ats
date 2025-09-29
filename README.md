# ATS Predictor with OCR Support

An advanced Applicant Tracking System (ATS) score predictor that analyzes the similarity between job descriptions and resumes using NLP techniques. Now includes OCR support for processing scanned PDF resumes!

## Features

- **📄 PDF Resume Processing**: Upload PDF resumes directly (text-based and scanned)
- **🔍 OCR Technology**: Extract text from scanned/image-based PDFs using Tesseract
- **🧠 Text Preprocessing**: Cleans and normalizes text using spaCy
- **📊 TF-IDF Vectorization**: Converts text to numerical vectors
- **🎯 Cosine Similarity**: Calculates similarity scores between documents
- **🔑 Missing Keywords Detection**: Identifies keywords present in job description but missing in resume
- **🌐 Web Interface**: User-friendly web interface for easy testing
- **🚀 REST API**: Flask-based API for easy integration

## Setup

### 1. Create Virtual Environment
```bash
python -m venv venv
```

### 2. Activate Virtual Environment
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Download spaCy Language Model
```bash
python -m spacy download en_core_web_sm
```

### 5. Install Tesseract OCR (for scanned PDFs)
**Windows:**
1. Download from: https://github.com/UB-Mannheim/tesseract/wiki
2. Install and add to PATH
3. Or the installer will be detected automatically

**Ubuntu/Debian:**
```bash
sudo apt install tesseract-ocr
```

**macOS:**
```bash
brew install tesseract
```

## Usage

### Running the Application
```bash
cd src
python api.py
```

The application will be available at `http://localhost:5000`

### Web Interface
Visit `http://localhost:5000` to use the user-friendly web interface:
1. Enter job description
2. Upload PDF resume (text-based or scanned)
3. Get instant ATS score and missing keywords

### API Endpoints

#### POST /predict_score
Calculate ATS score using text input.

**Request (JSON):**
```json
{
    "job_description": "We are looking for a Python developer with Flask experience",
    "resume": "I am a Python developer with Django and Flask experience"
}
```

#### POST /predict_score_pdf
Calculate ATS score using PDF upload.

**Request (Form Data):**
- `job_description`: Job description text
- `resume_file`: PDF file upload
- `include_extracted_text`: "true" to include extracted text in response (optional)

**Response:**
```json
{
    "ats_score": 85.5,
    "missing_keywords": ["looking"],
    "message": "The resume has a 85.5% match with the job description.",
    "pdf_info": {
        "num_pages": 2,
        "title": "Resume",
        "encrypted": false
    },
    "extracted_text_length": 1250
}
```

#### GET /health
Health check endpoint.

#### GET /api
API documentation.

#### GET /
Web interface.

## Project Structure
```
resume-ats/
├── src/
│   ├── __init__.py
│   ├── api.py           # Flask API
│   ├── extract_text.py  # Text preprocessing
│   └── similarity.py    # Similarity calculation
├── requirements.txt     # Dependencies
└── README.md           # This file
```

## Dependencies

### Core Dependencies
- **Flask**: Web framework for API and web interface
- **scikit-learn**: TF-IDF vectorization and cosine similarity
- **spaCy**: Natural language processing and text cleaning
- **NumPy**: Numerical operations

### OCR Dependencies
- **PyPDF2**: PDF text extraction
- **pdfplumber**: Advanced PDF processing
- **pytesseract**: OCR text extraction
- **Pillow**: Image processing
- **pdf2image**: PDF to image conversion
- **Tesseract OCR**: OCR engine (external dependency)

## Configuration Issues Fixed

1. **Import Dependencies**: Fixed missing imports between modules
2. **File Structure**: Moved source files to proper `src/` directory
3. **Requirements**: Added `requirements.txt` with proper dependencies
4. **Error Handling**: Added proper error handling in API
5. **Documentation**: Added comprehensive README and docstrings