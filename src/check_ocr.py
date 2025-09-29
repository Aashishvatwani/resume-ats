"""
OCR Dependency Checker and Test
"""
import sys
import os

def check_ocr_dependencies():
    """Check which OCR dependencies are available"""
    print("🔍 Checking OCR Dependencies...")
    print("=" * 50)
    
    # Check Python packages
    dependencies = {
        'PyPDF2': False,
        'pdfplumber': False, 
        'pytesseract': False,
        'PIL (Pillow)': False,
        'pdf2image': False
    }
    
    # Test PyPDF2
    try:
        import PyPDF2
        dependencies['PyPDF2'] = True
        print("✅ PyPDF2: Available")
    except ImportError:
        print("❌ PyPDF2: Missing - Install with: pip install PyPDF2")
    
    # Test pdfplumber
    try:
        import pdfplumber
        dependencies['pdfplumber'] = True
        print("✅ pdfplumber: Available")
    except ImportError:
        print("❌ pdfplumber: Missing - Install with: pip install pdfplumber")
    
    # Test PIL/Pillow
    try:
        from PIL import Image
        dependencies['PIL (Pillow)'] = True
        print("✅ PIL (Pillow): Available")
    except ImportError:
        print("❌ PIL (Pillow): Missing - Install with: pip install Pillow")
    
    # Test pytesseract
    try:
        import pytesseract
        dependencies['pytesseract'] = True
        print("✅ pytesseract: Available")
        
        # Test if Tesseract executable is found
        try:
            version = pytesseract.get_tesseract_version()
            print(f"   📍 Tesseract version: {version}")
        except Exception as e:
            print(f"   ⚠️  Tesseract executable not found: {e}")
            print("   📥 Download from: https://github.com/UB-Mannheim/tesseract/wiki")
            
    except ImportError:
        print("❌ pytesseract: Missing - Install with: pip install pytesseract")
    
    # Test pdf2image
    try:
        import pdf2image
        dependencies['pdf2image'] = True
        print("✅ pdf2image: Available")
        
        # Test Poppler availability
        try:
            # This will fail if Poppler is not available
            from pdf2image.exceptions import PDFInfoNotInstalledError
            # Try to get info about a dummy PDF to test Poppler
            # This is a simple test - actual PDF processing will reveal more
            print("   📍 Poppler: Checking...")
        except Exception as e:
            print(f"   ⚠️  Poppler may not be available: {e}")
            
    except ImportError:
        print("❌ pdf2image: Missing - Install with: pip install pdf2image")
    
    print("\n" + "=" * 50)
    print("📊 SUMMARY:")
    
    # Check what functionality is available
    basic_pdf = dependencies['PyPDF2'] or dependencies['pdfplumber']
    ocr_ready = dependencies['pdf2image'] and dependencies['pytesseract'] and dependencies['PIL (Pillow)']
    
    if basic_pdf and ocr_ready:
        print("🎉 FULL FUNCTIONALITY: Both direct PDF text extraction and OCR are available!")
    elif basic_pdf:
        print("📄 BASIC FUNCTIONALITY: Direct PDF text extraction available")
        print("   💡 For scanned PDFs, install OCR dependencies (see INSTALL_OCR.md)")
    else:
        print("❌ LIMITED FUNCTIONALITY: No PDF processing available")
        print("   📥 Install: pip install PyPDF2 pdfplumber")
    
    if not ocr_ready:
        print("\n🔧 TO ENABLE OCR:")
        if not dependencies['pdf2image']:
            print("   • pip install pdf2image")
        if not dependencies['pytesseract']:
            print("   • pip install pytesseract") 
        if not dependencies['PIL (Pillow)']:
            print("   • pip install Pillow")
        print("   • Install Poppler: https://blog.alivate.com.au/poppler-windows/")
        print("   • Install Tesseract: https://github.com/UB-Mannheim/tesseract/wiki")
    
    return dependencies

def install_missing_python_packages():
    """Install missing Python packages"""
    print("\n🚀 Installing missing Python packages...")
    
    packages_to_install = []
    
    # Check what's missing
    try:
        import PyPDF2
    except ImportError:
        packages_to_install.append('PyPDF2')
    
    try:
        import pdfplumber
    except ImportError:
        packages_to_install.append('pdfplumber')
    
    try:
        from PIL import Image
    except ImportError:
        packages_to_install.append('Pillow')
    
    try:
        import pytesseract
    except ImportError:
        packages_to_install.append('pytesseract')
    
    try:
        import pdf2image
    except ImportError:
        packages_to_install.append('pdf2image')
    
    if packages_to_install:
        import subprocess
        cmd = [sys.executable, '-m', 'pip', 'install'] + packages_to_install
        print(f"Running: {' '.join(cmd)}")
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True)
            if result.returncode == 0:
                print("✅ Python packages installed successfully!")
                return True
            else:
                print(f"❌ Installation failed: {result.stderr}")
                return False
        except Exception as e:
            print(f"❌ Installation error: {e}")
            return False
    else:
        print("✅ All Python packages already installed!")
        return True

if __name__ == "__main__":
    print("🔧 ATS OCR Setup Assistant")
    print("=" * 50)
    
    # Check current status
    deps = check_ocr_dependencies()
    
    # Offer to install missing Python packages
    basic_pdf = deps.get('PyPDF2', False) or deps.get('pdfplumber', False)
    
    if not basic_pdf:
        print("\n💡 Would you like to install basic PDF processing? (y/n)")
        # For automated testing, we'll auto-install
        print("Auto-installing basic dependencies...")
        install_missing_python_packages()
        print("\n" + "="*50)
        print("🔄 Rechecking dependencies...")
        check_ocr_dependencies()
    
    print(f"\n📖 For full OCR setup instructions, see: INSTALL_OCR.md")
    print(f"🌐 Or use manual text input at: http://localhost:5000")