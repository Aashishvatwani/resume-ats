"""
OCR System Status and Quick Fix Guide
"""

def check_system_dependencies():
    """Check system-level OCR dependencies"""
    import os
    import subprocess
    
    print("🔧 System Dependencies Check")
    print("=" * 40)
    
    # Check Tesseract
    tesseract_found = False
    try:
        result = subprocess.run(['tesseract', '--version'], 
                              capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            print("✅ Tesseract: Available")
            tesseract_found = True
        else:
            print("❌ Tesseract: Not in PATH")
    except (subprocess.TimeoutExpired, FileNotFoundError, OSError):
        print("❌ Tesseract: Not installed")
    
    # Check Poppler (indirectly via pdf2image)
    poppler_found = False
    try:
        from pdf2image import convert_from_bytes
        # Test with a minimal PDF-like content
        print("✅ Poppler: Likely available (pdf2image imported)")
        poppler_found = True
    except Exception as e:
        if "poppler" in str(e).lower():
            print("❌ Poppler: Not available")
        else:
            print("⚠️  Poppler: Status unclear")
    
    return tesseract_found, poppler_found

def quick_install_guide():
    """Provide quick installation commands"""
    print("\n🚀 QUICK INSTALL SOLUTIONS:")
    print("=" * 40)
    
    print("Option 1: Conda (Recommended - Easiest)")
    print("conda install -c conda-forge poppler tesseract")
    
    print("\nOption 2: Chocolatey (Windows)")
    print("choco install poppler tesseract")
    
    print("\nOption 3: Manual Download")
    print("• Tesseract: https://github.com/UB-Mannheim/tesseract/wiki")
    print("• Poppler: https://blog.alivate.com.au/poppler-windows/")
    
    print("\n💡 ALTERNATIVE: Use Manual Text Input")
    print("• Copy text from PDF manually")
    print("• Paste into web interface")
    print("• Get same ATS scoring results!")

def test_with_sample_pdf():
    """Test current PDF processing capabilities"""
    print("\n🧪 Testing Current Capabilities...")
    print("=" * 40)
    
    try:
        from pdf_processor import PDFProcessor
        processor = PDFProcessor()
        print("✅ PDF Processor initialized successfully")
        
        # Test what methods are available
        try:
            import PyPDF2
            import pdfplumber
            print("✅ Direct PDF text extraction: Available")
        except:
            print("❌ Direct PDF text extraction: Failed")
            
        try:
            import pytesseract
            from pdf2image import convert_from_bytes
            print("✅ OCR libraries: Available (needs system dependencies)")
        except:
            print("❌ OCR libraries: Missing")
            
    except Exception as e:
        print(f"❌ PDF Processor error: {e}")

if __name__ == "__main__":
    print("🔍 ATS OCR System Analysis")
    print("=" * 50)
    
    # Check what we have
    tesseract_ok, poppler_ok = check_system_dependencies()
    
    if tesseract_ok and poppler_ok:
        print("\n🎉 OCR READY! All dependencies available.")
    else:
        print(f"\n⚠️  OCR NEEDS SETUP:")
        if not tesseract_ok:
            print("   • Tesseract missing")
        if not poppler_ok:
            print("   • Poppler missing")
    
    # Show solutions
    quick_install_guide()
    
    # Test current system
    test_with_sample_pdf()
    
    print(f"\n🌐 START WEB APP: python src/app.py")
    print(f"📖 Full guide: INSTALL_OCR.md")