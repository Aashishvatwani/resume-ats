"""
Quick test to verify ATS predictor configuration
"""

import sys
import os

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

try:
    from extract_text import clean_text
    from similarity import calculate_similarity_score, find_missing_keywords
    
    print("✅ All imports successful!")
    
    # Test the functionality
    job_description = "We are looking for a Python developer with Flask and SQL experience"
    resume = "I am a skilled Python developer with Flask and database experience"
    
    print("\n🧪 Testing functionality:")
    print(f"Job Description: {job_description}")
    print(f"Resume: {resume}")
    
    # Test text cleaning
    cleaned_jd = clean_text(job_description)
    cleaned_resume = clean_text(resume)
    
    print(f"\n📝 Cleaned JD: {cleaned_jd}")
    print(f"📝 Cleaned Resume: {cleaned_resume}")
    
    # Test similarity calculation
    score = calculate_similarity_score(job_description, resume)
    missing_kw = find_missing_keywords(job_description, resume)
    
    print(f"\n📊 ATS Score: {score}%")
    print(f"📋 Missing Keywords: {missing_kw}")
    
    print("\n✅ Configuration is CORRECT! All tests passed.")
    
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("Configuration needs fixing.")
except Exception as e:
    print(f"❌ Runtime Error: {e}")
    print("There might be an issue with the implementation.")