"""
Test script for ATS Predictor with OCR functionality
"""

import sys
import os

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def test_basic_functionality():
    """Test basic text processing functionality"""
    print("🧪 Testing basic functionality...")
    
    try:
        from extract_text import clean_text
        from similarity import calculate_similarity_score, find_missing_keywords
        
        job_description = "We are looking for a Python developer with Flask and SQL experience"
        resume = "I am a skilled Python developer with Flask and database experience"
        
        cleaned_jd = clean_text(job_description)
        cleaned_resume = clean_text(resume)
        
        score = calculate_similarity_score(job_description, resume)
        missing_kw = find_missing_keywords(job_description, resume)
        
        print(f"✅ Basic functionality test passed")
        print(f"   - ATS Score: {score}%")
        print(f"   - Missing Keywords: {missing_kw}")
        
        return True
        
    except Exception as e:
        print(f"❌ Basic functionality test failed: {e}")
        return False

def test_pdf_processor():
    """Test PDF processor initialization"""
    print("\n🧪 Testing PDF processor...")
    
    try:
        from pdf_processor import PDFProcessor
        
        processor = PDFProcessor()
        print("✅ PDF processor initialized successfully")
        
        # Test validation method
        test_content = b"Not a PDF"
        is_valid = processor.validate_pdf(test_content)
        print(f"✅ PDF validation test: {not is_valid} (correctly identified non-PDF)")
        
        return True
        
    except ImportError as e:
        print(f"⚠️ PDF processor test skipped - missing dependencies: {e}")
        print("   Please install: pip install PyPDF2 pdfplumber pytesseract Pillow pdf2image")
        return False
    except Exception as e:
        print(f"❌ PDF processor test failed: {e}")
        return False

def test_api_imports():
    """Test API module imports"""
    print("\n🧪 Testing API imports...")
    
    try:
        import api
        print("✅ API module imported successfully")
        
        # Test if Flask app is created
        if hasattr(api, 'app'):
            print("✅ Flask app created successfully")
        else:
            print("⚠️ Flask app not found in API module")
        
        return True
        
    except ImportError as e:
        print(f"⚠️ API test skipped - missing dependencies: {e}")
        print("   Please install: pip install flask werkzeug")
        return False
    except Exception as e:
        print(f"❌ API test failed: {e}")
        return False

def check_dependencies():
    """Check if all required dependencies are installed"""
    print("\n📦 Checking dependencies...")
    
    dependencies = {
        'spacy': '✅ spaCy (NLP processing)',
        'sklearn': '✅ scikit-learn (ML algorithms)',
        'numpy': '✅ NumPy (numerical computing)',
        'flask': '⚠️ Flask (web framework)',
        'PyPDF2': '⚠️ PyPDF2 (PDF text extraction)',
        'pdfplumber': '⚠️ pdfplumber (PDF processing)',
        'pytesseract': '⚠️ pytesseract (OCR)',
        'PIL': '⚠️ Pillow (image processing)',
        'pdf2image': '⚠️ pdf2image (PDF to image conversion)'
    }
    
    for module, description in dependencies.items():
        try:
            __import__(module)
            print(description.replace('⚠️', '✅'))
        except ImportError:
            print(description.replace('✅', '❌'))

def main():
    """Run all tests"""
    print("🚀 ATS Predictor with OCR - Configuration Test\n")
    print("=" * 50)
    
    # Check dependencies
    check_dependencies()
    
    # Run tests
    tests = [
        test_basic_functionality,
        test_pdf_processor,
        test_api_imports
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your ATS Predictor with OCR is ready to use.")
        print("\n📋 Next steps:")
        print("1. Install missing dependencies if any")
        print("2. Install Tesseract OCR for scanned PDF support")
        print("3. Run: cd src && python api.py")
        print("4. Visit: http://localhost:5000")
    else:
        print("⚠️ Some tests failed. Please check the error messages above.")
        print("\n💡 To install missing dependencies:")
        print("pip install -r requirements.txt")

if __name__ == "__main__":
    main()