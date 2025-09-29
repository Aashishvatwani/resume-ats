# Setup and Run Instructions

## Prerequisites
- Python 3.8 or higher
- pip package manager

## Installation Steps

1. **Navigate to project directory:**
   ```bash
   cd "e:\maid hiring\resume-ats"
   ```

2. **Activate virtual environment:**
   ```bash
   venv\Scripts\activate
   ```

3. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download spaCy language model:**
   ```bash
   python -m spacy download en_core_web_sm
   ```

5. **Run the API:**
   ```bash
   cd src
   python api.py
   ```

## Testing the API

You can test the API using curl or any HTTP client:

```bash
curl -X POST http://localhost:5000/predict_score \
  -H "Content-Type: application/json" \
  -d '{
    "job_description": "We are looking for a Python developer with Flask and SQL experience",
    "resume": "I am a skilled Python developer with Flask and database experience"
  }'
```

## Configuration Status: ✅ FIXED

All configuration issues have been resolved:

1. ✅ **Import Dependencies**: Fixed import statements between modules
2. ✅ **File Structure**: Reorganized files in proper directory structure
3. ✅ **Requirements**: Added requirements.txt with all dependencies
4. ✅ **Error Handling**: Added proper exception handling
5. ✅ **Documentation**: Added comprehensive documentation
6. ✅ **API Endpoints**: Added health check and documentation endpoints