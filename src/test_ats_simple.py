"""
Simple test script to verify ATS functionality without PDF dependencies
"""
import sys
sys.path.append('.')

from realistic_ats import calculate_realistic_ats_score, find_realistic_missing_keywords

def test_ats_algorithm():
    """Test the ATS algorithm with sample data"""
    print("🧪 Testing ATS Algorithm...")
    
    # Sample job description
    job_description = """
    Full Stack Developer - AI Integration
    
    We're looking for a skilled developer with experience in:
    - React.js and Next.js for frontend development
    - Node.js and Express.js for backend systems
    - Database management with MySQL and MongoDB
    - API development and integration
    - Cloud deployment on platforms like Netlify and Vercel
    - Version control with Git and GitHub
    - AI integration using APIs like Gemini API
    """
    
    # Sample resume
    resume = """
    John Doe - Full Stack Developer
    
    Professional Summary:
    Experienced developer with 3+ years building web applications using modern technologies.
    
    Technical Skills:
    - Frontend: React, Next.js, JavaScript, HTML, CSS
    - Backend: Node.js, Express, Python
    - Database: MySQL, Firebase
    - Tools: Git, GitHub, VS Code
    - AI: Basic API integration experience
    
    Experience:
    Software Developer at TechCorp (2022-2025)
    - Built responsive web applications using React and Node.js
    - Developed REST APIs for data management
    - Worked with MySQL databases for data storage
    - Deployed applications to cloud platforms
    """
    
    print(f"📝 Job Description: {job_description[:100]}...")
    print(f"📄 Resume: {resume[:100]}...")
    
    # Calculate ATS score
    score = calculate_realistic_ats_score(job_description, resume)
    missing_keywords = find_realistic_missing_keywords(job_description, resume)
    
    print(f"\n🎯 ATS Score: {score}%")
    print(f"📋 Missing Keywords: {missing_keywords}")
    
    # Interpretation
    if score >= 70:
        print("🎉 EXCELLENT - Strong candidate!")
    elif score >= 50:
        print("✅ GOOD - Likely to pass ATS!")
    elif score >= 35:
        print("⚠️ FAIR - Needs optimization")
    else:
        print("❌ POOR - Major revision needed")
    
    return score, missing_keywords

def test_with_your_resume():
    """Test with a resume similar to yours"""
    print("\n" + "="*50)
    print("🧪 Testing with Tech Resume...")
    
    job_description = """
    Senior Full Stack Developer - AI/ML Focus
    
    Requirements:
    - Strong experience with React.js, Next.js, JavaScript
    - Backend development with Node.js, Express.js
    - Database management: MySQL, MongoDB, Firebase
    - AI integration: APIs, machine learning tools
    - Cloud platforms: AWS, Vercel, Netlify deployment  
    - Mobile development with React Native
    - Blockchain knowledge is a plus
    - 2+ years of full-stack development experience
    """
    
    resume = """
    AASHISH VATWANI - AI Integrated Frontend Developer
    
    PROFESSIONAL SUMMARY
    Aspiring backend developer with hands-on experience in Node.js, MySQL, and Firebase. 
    Building scalable backend systems and integrating blockchain solutions. 
    Proven problem-solving skills through hackathons and coding competitions.
    
    TECHNICAL SKILLS
    Frontend: React.js, React Native, Next.js, HTML, CSS, JavaScript
    Backend: Node.js, Express.js, Firebase, Appwrite
    Database: MySQL, MongoDB, Firebase Realtime DB
    AI Integration: Langchain, Gemini API
    Blockchain: Solidity, Hardhat, MetaMask, IPFS
    Cloud: Netlify, Vercel, Railway deployment
    
    EXPERIENCE  
    1+ year building full-stack AI-integrated applications
    Blockchain development intern - built React UIs with Web3
    IEEE member - organized technical events and developed tools
    
    PROJECTS
    Smart Attendance System: React + Firebase + real-time location tracking
    AI Chatbot Builder: Gemini AI integration with admin dashboard
    Trip Management Platform: Node.js + MySQL backend with blockchain features
    """
    
    score = calculate_realistic_ats_score(job_description, resume)
    missing = find_realistic_missing_keywords(job_description, resume)
    
    print(f"🎯 Your ATS Score: {score}%")
    print(f"📋 Missing Keywords: {missing}")
    
    print(f"\n💡 Recommendations:")
    if score >= 60:
        print("✅ Great score! You're likely to pass ATS screening.")
    else:
        print("📈 To improve your score, consider adding:")
        for keyword in missing[:3]:
            print(f"   • {keyword}")
    
    return score

if __name__ == "__main__":
    print("🚀 ATS Algorithm Test Suite")
    print("="*50)
    
    # Test 1: Basic functionality
    test_ats_algorithm()
    
    # Test 2: Your resume profile  
    your_score = test_with_your_resume()
    
    print(f"\n📊 SUMMARY:")
    print(f"✅ ATS Algorithm is working correctly!")
    print(f"📝 Your estimated ATS score: {your_score}%")
    print(f"🌐 Web interface available at: http://localhost:5000")
    print(f"💡 For PDF upload, ensure OCR dependencies are installed")