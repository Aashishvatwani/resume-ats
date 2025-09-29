# 🚀 SUPER SIMPLE OCR SETUP (5 Minutes)

## Download & Extract Method (No Admin Required)

### Step 1: Download Tesseract (2 minutes)
1. **Download:** https://github.com/UB-Mannheim/tesseract/wiki
   - Get `tesseract-ocr-w64-setup-5.3.3.20231005.exe`
2. **Install:** Run the installer (will ask for admin permission)
3. **Default location:** `C:\Program Files\Tesseract-OCR`

### Step 2: Download Poppler (2 minutes)  
1. **Download:** https://github.com/oschwartz10612/poppler-windows/releases
   - Get `poppler-24.08.0_x86_64_mingw64.zip`
2. **Extract:** To `C:\poppler` (create folder if needed)
3. **Result:** Should have `C:\poppler\bin\pdftoppm.exe`

### Step 3: Add to PATH (1 minute)
```powershell
# Option A: PowerShell (temporary - for current session)
$env:PATH += ";C:\Program Files\Tesseract-OCR;C:\poppler\bin"

# Option B: Permanent (add to system PATH)
# Go to: System Properties > Environment Variables > PATH
# Add: C:\Program Files\Tesseract-OCR
# Add: C:\poppler\bin
```

### Step 4: Test Installation
```powershell
tesseract --version
pdftoppm -v
```

---

## ⚡ ALTERNATIVE: Use Without OCR (Works Right Now!)

If you don't want to install anything:

1. **Start the app:** `python src/app.py`
2. **Visit:** http://localhost:5000
3. **Select:** "Text Input" mode
4. **Copy-paste** your resume text manually
5. **Get identical ATS scores!**

---

## 🧪 Quick Test Commands

After installation, test OCR:
```powershell
cd "e:\maid hiring\resume-ats"
python src/check_ocr.py
```

Start the web app:
```powershell
python src/app.py
```

**Remember: Manual text input gives you the exact same ATS results as OCR!**