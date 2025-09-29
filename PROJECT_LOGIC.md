# ATS Predictor with OCR - Complete Project Logic

## 🎯 Project Overview

The ATS (Applicant Tracking System) Predictor is a web-based application that analyzes the similarity between job descriptions and resumes. It includes OCR (Optical Character Recognition) capabilities to extract text from PDF resumes and calculates compatibility scores to help job seekers optimize their resumes.

## 🏗️ Architecture & Components

### 1. **Core Modules**

#### A. Text Processing (`extract_text.py`, `simple_similarity.py`)
```
Job Description Text + Resume Text → Text Cleaning → Similarity Analysis → ATS Score
```

**Functions:**
- `simple_clean_text()`: Removes stop words, punctuation, numbers
- `calculate_similarity_score()`: Uses TF-IDF + Cosine Similarity or Jaccard Similarity
- `find_missing_keywords()`: Identifies missing keywords from job description

#### B. PDF Processing (`pdf_processor.py`)
```
PDF File → Text Extraction (Multiple Methods) → Clean Text → Ready for Analysis
```

**Methods (in order of preference):**
1. **Direct Text Extraction**: For text-based PDFs using `pdfplumber` or `PyPDF2`
2. **OCR Extraction**: For scanned PDFs using `pytesseract` + `pdf2image`

#### C. Web Interface (`app.py`)
```
Web Form → File Upload/Text Input → Processing → Results Display
```

**Features:**
- Dual input modes: Manual text or PDF upload
- Real-time dependency checking
- Responsive web interface
- Error handling and user feedback

## 🔄 Complete Workflow

### **Step 1: Input Processing**
```
User Input → Validation → Route to Processing
```

**Two Input Types:**
- **Manual Text**: Direct paste of job description and resume text
- **PDF Upload**: File upload with automatic text extraction

### **Step 2: Text Extraction (for PDFs)**
```python
PDF File → Validation → Extract Text → Clean Text
```

**Process Flow:**
1. **PDF Validation**: Check if file is valid PDF
2. **Direct Extraction**: Try pdfplumber/PyPDF2 first (faster, more accurate for text PDFs)
3. **OCR Fallback**: Use pytesseract for scanned documents (if dependencies available)
4. **Error Handling**: Graceful degradation if OCR not available

### **Step 3: Text Preprocessing**
```python
Raw Text → Lowercase → Remove Punctuation → Remove Stop Words → Clean Text
```

**Cleaning Process:**
- Convert to lowercase
- Remove punctuation and numbers
- Filter out common stop words (a, an, the, is, etc.)
- Keep only meaningful words (length > 2)

### **Step 4: Similarity Calculation**
```python
Job Description + Resume → Feature Vectors → Similarity Score (0-100%)
```

**Two Methods Available:**
1. **TF-IDF + Cosine Similarity** (if scikit-learn available):
   - Converts text to numerical vectors
   - Calculates cosine similarity between vectors
   - More accurate, industry-standard approach

2. **Jaccard Similarity** (fallback):
   - Word set intersection/union
   - Simple but effective for basic comparison

### **Step 5: Keyword Analysis**
```python
Missing Keywords = Job Description Keywords - Resume Keywords
```

**Analysis Includes:**
- Words present in job description but missing from resume
- Match percentage calculation
- Top 10 most important missing keywords

### **Step 6: Results Generation**
```python
Similarity Score + Missing Keywords + PDF Info → JSON Response → Web Display
```

## 🗂️ File Structure & Responsibilities

```
resume-ats/
├── src/                          # Main source code
│   ├── app.py                    # 🌐 Flask web application (main entry point)
│   ├── pdf_processor.py          # 📄 PDF text extraction with OCR
│   ├── simple_similarity.py      # 🧮 Text similarity calculations
│   ├── api.py                    # 🔌 REST API endpoints
│   └── __init__.py              # 📦 Package initialization
├── requirements.txt              # 📋 Python dependencies
├── README.md                     # 📖 Project documentation
├── OCR_SETUP.md                 # ⚙️ OCR installation guide
└── venv/                        # 🐍 Virtual environment
```

## 🔧 Technical Implementation Details

### **Dependency Management**
```python
# Graceful degradation - works even if some libraries missing
try:
    import sklearn  # Advanced similarity calculation
except ImportError:
    # Fall back to basic Jaccard similarity
    
try:
    import pytesseract, pdf2image  # OCR capabilities
except ImportError:
    # Text-based PDFs only, manual input still works
```

### **Error Handling Strategy**
1. **PDF Processing**: Multiple extraction methods with fallbacks
2. **OCR Failures**: Clear error messages with setup instructions
3. **Dependency Issues**: Automatic detection and graceful degradation
4. **File Validation**: Size limits, format checks, corruption detection

### **API Endpoints**

#### `GET /` - Main Interface
- Displays web form with dependency status
- Shows available features based on installed libraries

#### `POST /predict_score` - Core Functionality
```json
Input: {
  "job_description": "string",
  "resume_text": "string" OR "resume_pdf": file
}

Output: {
  "ats_score": 85.5,
  "missing_keywords": ["sql", "docker"],
  "message": "Resume has 85.5% match...",
  "pdf_info": { "pages": 2, "method": "direct" }
}
```

#### `GET /health` - System Status
- Reports availability of all dependencies
- Useful for monitoring and troubleshooting

## 🎲 Algorithm Logic

### **1. Text Similarity Algorithm**
```python
def calculate_ats_score(job_desc, resume):
    # Clean both texts
    clean_jd = clean_text(job_desc)
    clean_resume = clean_text(resume)
    
    # Method 1: TF-IDF + Cosine Similarity
    if sklearn_available:
        vectors = TfidfVectorizer().fit_transform([clean_jd, clean_resume])
        similarity = cosine_similarity(vectors)[0,1] * 100
    
    # Method 2: Jaccard Similarity (fallback)
    else:
        words_jd = set(clean_jd.split())
        words_resume = set(clean_resume.split())
        similarity = len(words_jd & words_resume) / len(words_jd | words_resume) * 100
    
    return similarity
```

### **2. PDF Text Extraction Priority**
```python
def extract_pdf_text(pdf_bytes):
    try:
        # Priority 1: Direct text extraction (fast, accurate)
        text = extract_direct(pdf_bytes)
        if len(text) > 30:  # Substantial text found
            return text
            
        # Priority 2: OCR extraction (slower, for scanned docs)
        if ocr_available:
            text = extract_ocr(pdf_bytes)
            return text
    except Exception:
        return fallback_extraction()
```

## 🚀 Usage Scenarios

### **Scenario 1: Job Seeker Optimization**
1. Upload resume PDF + paste job description
2. Get ATS score and missing keywords
3. Update resume to include missing keywords
4. Re-test to improve score

### **Scenario 2: HR Screening**
1. Compare multiple resumes against job description
2. Get objective similarity scores
3. Identify best matches for further review

### **Scenario 3: Resume Analysis**
1. Test resume against multiple job descriptions
2. Find common missing skills across positions
3. Optimize resume for better ATS compatibility

## 🛠️ Configuration & Setup

### **Minimal Setup (Text-only)**
- Flask + basic Python libraries
- Works with manual text input only
- No OCR capabilities

### **Full Setup (with OCR)**
- All Python libraries + Tesseract + Poppler
- Complete PDF processing capabilities
- Both text and scanned document support

### **Current System Status**
The application automatically detects available dependencies and adjusts functionality accordingly, ensuring it works in any environment while providing enhanced features when dependencies are available.

## 🎯 Key Benefits

1. **Flexibility**: Works with or without OCR dependencies
2. **Accuracy**: Multiple similarity calculation methods
3. **User-Friendly**: Web interface with clear feedback
4. **Robust**: Comprehensive error handling
5. **Scalable**: Clean modular architecture
6. **Educational**: Shows exactly what keywords are missing

This architecture ensures the ATS predictor provides valuable insights to users while being resilient to dependency and environment issues.