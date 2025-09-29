from flask import Flask, request, jsonify, render_template_string
import os
import sys

# Add the src directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import our modules
from pdf_processor import PDFProcessor, PYPDF2_AVAILABLE, PDFPLUMBER_AVAILABLE, PDF2IMAGE_AVAILABLE, PYTESSERACT_AVAILABLE
from realistic_ats import calculate_realistic_ats_score as calculate_similarity_score, find_realistic_missing_keywords as find_missing_keywords

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# HTML template for the web interface
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>ATS Score Predictor with OCR</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 1200px; margin: 0 auto; padding: 20px; }
        .container { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
        .section { background: #f5f5f5; padding: 20px; border-radius: 8px; }
        textarea { width: 100%; height: 200px; margin: 10px 0; }
        input[type="file"] { margin: 10px 0; }
        button { background: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 4px; cursor: pointer; }
        button:hover { background: #0056b3; }
        .result { background: #e9f7ef; padding: 15px; border-radius: 8px; margin: 20px 0; }
        .error { background: #fdeaea; color: #721c24; padding: 15px; border-radius: 8px; margin: 20px 0; }
        .status { background: #d1ecf1; padding: 10px; border-radius: 4px; margin: 10px 0; font-size: 14px; }
        .dependencies { background: #fff3cd; padding: 15px; border-radius: 8px; margin: 20px 0; }
    </style>
</head>
<body>
    <h1>ATS Score Predictor with OCR Support</h1>
    
    <div class="dependencies">
        <h3>📋 System Status</h3>
        <div class="status">PyPDF2: {{ '✅ Available' if pypdf2 else '❌ Not Available' }}</div>
        <div class="status">pdfplumber: {{ '✅ Available' if pdfplumber else '❌ Not Available' }}</div>
        <div class="status">pytesseract: {{ '✅ Available' if pytesseract else '❌ Not Available' }}</div>
        <div class="status">pdf2image: {{ '✅ Available' if pdf2image else '❌ Not Available' }}</div>
        {% if not (pytesseract and pdf2image) %}
        <p><strong>Note:</strong> OCR functionality is limited. See <a href="/setup-guide">Setup Guide</a> for installation instructions.</p>
        {% endif %}
    </div>
    
    <form id="ats-form" enctype="multipart/form-data">
        <div class="container">
            <div class="section">
                <h3>📄 Job Description</h3>
                <textarea id="job_description" name="job_description" placeholder="Enter job description here..." required></textarea>
            </div>
            
            <div class="section">
                <h3>📋 Resume</h3>
                <label>
                    <input type="radio" name="input_type" value="text" checked> Manual Text Input
                </label><br>
                <label>
                    <input type="radio" name="input_type" value="pdf"> PDF Upload
                </label>
                
                <div id="text-input">
                    <textarea id="resume_text" name="resume_text" placeholder="Enter resume text here..."></textarea>
                </div>
                
                <div id="pdf-input" style="display: none;">
                    <input type="file" id="resume_pdf" name="resume_pdf" accept=".pdf">
                </div>
            </div>
        </div>
        
        <button type="submit">Calculate ATS Score</button>
    </form>
    
    <div id="result"></div>
    
    <script>
        // Toggle between text and PDF input
        document.querySelectorAll('input[name="input_type"]').forEach(radio => {
            radio.addEventListener('change', function() {
                const textInput = document.getElementById('text-input');
                const pdfInput = document.getElementById('pdf-input');
                
                if (this.value === 'text') {
                    textInput.style.display = 'block';
                    pdfInput.style.display = 'none';
                    document.getElementById('resume_text').required = true;
                    document.getElementById('resume_pdf').required = false;
                } else {
                    textInput.style.display = 'none';
                    pdfInput.style.display = 'block';
                    document.getElementById('resume_text').required = false;
                    document.getElementById('resume_pdf').required = true;
                }
            });
        });
        
        // Handle form submission
        document.getElementById('ats-form').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const resultDiv = document.getElementById('result');
            resultDiv.innerHTML = '<div class="status">Processing...</div>';
            
            const formData = new FormData(this);
            
            try {
                const response = await fetch('/predict_score', {
                    method: 'POST',
                    body: formData
                });
                
                const data = await response.json();
                
                if (response.ok) {
                    resultDiv.innerHTML = `
                        <div class="result">
                            <h3>🎯 ATS Score Results</h3>
                            <p><strong>Match Score:</strong> ${data.ats_score}%</p>
                            <p><strong>Message:</strong> ${data.message}</p>
                            <h4>📝 Missing Keywords:</h4>
                            <p>${data.missing_keywords.length > 0 ? data.missing_keywords.join(', ') : 'None - Great job!'}</p>
                            ${data.pdf_info ? `<h4>📊 PDF Info:</h4><pre>${JSON.stringify(data.pdf_info, null, 2)}</pre>` : ''}
                        </div>
                    `;
                } else {
                    resultDiv.innerHTML = `<div class="error">❌ ${data.error}</div>`;
                }
            } catch (error) {
                resultDiv.innerHTML = `<div class="error">❌ Network error: ${error.message}</div>`;
            }
        });
    </script>
</body>
</html>
'''

@app.route('/')
def home():
    """Home page with the ATS interface"""
    return render_template_string(HTML_TEMPLATE, 
                                pypdf2=PYPDF2_AVAILABLE,
                                pdfplumber=PDFPLUMBER_AVAILABLE, 
                                pytesseract=PYTESSERACT_AVAILABLE,
                                pdf2image=PDF2IMAGE_AVAILABLE)

@app.route('/predict_score', methods=['POST'])
def predict_score():
    """Calculate ATS score from text or PDF input"""
    try:
        job_description = request.form.get('job_description', '').strip()
        
        if not job_description:
            return jsonify({'error': 'Job description is required'}), 400
        
        # Handle different input types
        input_type = request.form.get('input_type', 'text')
        resume_text = ""
        pdf_info = None
        
        if input_type == 'pdf':
            # Handle PDF upload
            if 'resume_pdf' not in request.files:
                return jsonify({'error': 'No PDF file uploaded'}), 400
            
            file = request.files['resume_pdf']
            if file.filename == '':
                return jsonify({'error': 'No file selected'}), 400
            
            if not file.filename.lower().endswith('.pdf'):
                return jsonify({'error': 'Please upload a PDF file'}), 400
            
            # Process PDF
            try:
                pdf_content = file.read()
                processor = PDFProcessor()
                
                if not processor.validate_pdf(pdf_content):
                    return jsonify({'error': 'Invalid PDF file'}), 400
                
                pdf_info = processor.get_pdf_info(pdf_content)
                resume_text = processor.extract_text_from_pdf(pdf_content, file.filename)
                
            except Exception as e:
                error_msg = str(e)
                
                # Provide helpful guidance for common OCR issues
                if "Poppler" in error_msg or "poppler" in error_msg:
                    friendly_msg = (
                        "❌ OCR Setup Required: Poppler not found!\n\n"
                        "🚀 QUICK FIXES:\n"
                        "• Option 1: conda install -c conda-forge poppler tesseract\n"
                        "• Option 2: See QUICK_OCR_FIX.md for detailed instructions\n"
                        "• Option 3: Copy text manually and use 'Text Input' mode\n\n"
                        "💡 Manual text input gives identical ATS scores!"
                    )
                elif "Tesseract" in error_msg or "tesseract" in error_msg:
                    friendly_msg = (
                        "❌ OCR Setup Required: Tesseract not found!\n\n"
                        "🚀 QUICK FIXES:\n"
                        "• Option 1: conda install -c conda-forge tesseract\n" 
                        "• Option 2: Download from https://github.com/UB-Mannheim/tesseract/wiki\n"
                        "• Option 3: Copy text manually and use 'Text Input' mode\n\n"
                        "💡 Manual text input gives identical ATS scores!"
                    )
                else:
                    friendly_msg = f"Error processing PDF: {error_msg}\n\n💡 Try copying text manually and using 'Text Input' mode for identical results!"
                
                return jsonify({'error': friendly_msg}), 400
        else:
            # Handle text input
            resume_text = request.form.get('resume_text', '').strip()
        
        if not resume_text:
            return jsonify({'error': 'Resume content is required'}), 400
        
        # Calculate similarity score
        score = calculate_similarity_score(job_description, resume_text)
        missing_keywords = find_missing_keywords(job_description, resume_text)
        
        response_data = {
            'ats_score': score,
            'missing_keywords': missing_keywords,
            'message': f'The resume has a {score}% match with the job description.',
        }
        
        if pdf_info:
            response_data['pdf_info'] = pdf_info
        
        return jsonify(response_data)
        
    except Exception as e:
        return jsonify({'error': f'Internal server error: {str(e)}'}), 500

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy', 
        'message': 'ATS Predictor API is running',
        'dependencies': {
            'pypdf2': PYPDF2_AVAILABLE,
            'pdfplumber': PDFPLUMBER_AVAILABLE,
            'pytesseract': PYTESSERACT_AVAILABLE,
            'pdf2image': PDF2IMAGE_AVAILABLE
        }
    })

@app.route('/setup-guide')
def setup_guide():
    """OCR setup guide"""
    guide_text = '''
    <html><head><title>OCR Setup Guide</title></head><body style="font-family: Arial; max-width: 800px; margin: 0 auto; padding: 20px;">
    <h1>OCR Setup Guide</h1>
    <h2>Required Components</h2>
    <h3>1. Tesseract OCR</h3>
    <p>Download from: <a href="https://github.com/UB-Mannheim/tesseract/wiki">Tesseract for Windows</a></p>
    <p>Install to: C:\\Program Files\\Tesseract-OCR\\</p>
    
    <h3>2. Poppler</h3>
    <p>Download from: <a href="https://blog.alivate.com.au/poppler-windows/">Poppler for Windows</a></p>
    <p>Extract and add bin folder to PATH</p>
    
    <h2>Alternative: Use Text Input</h2>
    <p>If OCR setup is complex, you can still use the application by copying and pasting text from your PDF.</p>
    
    <p><a href="/">← Back to ATS Predictor</a></p>
    </body></html>
    '''
    return guide_text

if __name__ == '__main__':
    print("🚀 Starting ATS Predictor with OCR Support...")
    print(f"📊 PDF Processing: {'✅' if (PYPDF2_AVAILABLE or PDFPLUMBER_AVAILABLE) else '❌'}")
    print(f"🔍 OCR Support: {'✅' if (PYTESSERACT_AVAILABLE and PDF2IMAGE_AVAILABLE) else '❌ Limited'}")
    print("📝 Manual text input is always available")
    print("\n🌐 Open http://localhost:5000 in your browser")
    
    app.run(debug=True, host='0.0.0.0', port=5000)