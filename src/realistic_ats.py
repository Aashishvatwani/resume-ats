"""
Realistic ATS Scoring Algorithm
Based on how actual ATS systems work in the industry
"""

import re
import string
from collections import Counter
from typing import List, Dict, Set

# Technical skills have higher weight in ATS systems
TECHNICAL_SKILLS = {
    # Frontend Technologies
    'react', 'reactjs', 'react.js', 'nextjs', 'next.js', 'next', 'vue', 'angular',
    'javascript', 'typescript', 'html', 'css', 'sass', 'bootstrap', 'tailwind',
    
    # Backend Technologies  
    'nodejs', 'node.js', 'node', 'express', 'expressjs', 'express.js',
    'python', 'django', 'flask', 'java', 'spring', 'php', 'laravel',
    
    # Databases
    'mysql', 'mongodb', 'postgresql', 'redis', 'firebase', 'sql', 'nosql',
    'database', 'databases', 'db',
    
    # Cloud & DevOps
    'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git', 'github',
    'netlify', 'vercel', 'railway', 'heroku', 'cloud', 'devops',
    
    # AI & APIs
    'api', 'apis', 'rest', 'graphql', 'ai', 'ml', 'machinelearning', 'langchain',
    'gemini', 'openai', 'chatgpt',
    
    # Mobile & Other
    'reactnative', 'react-native', 'mobile', 'ios', 'android', 'flutter',
    'blockchain', 'web3', 'solidity', 'smart', 'contracts'
}

# Important experience keywords
EXPERIENCE_KEYWORDS = {
    'experience', 'years', 'senior', 'junior', 'lead', 'developer', 'engineer',
    'full-stack', 'fullstack', 'frontend', 'backend', 'full', 'stack'
}

# Action words that ATS systems look for
ACTION_WORDS = {
    'develop', 'developed', 'build', 'built', 'create', 'created', 'implement', 'implemented',
    'design', 'designed', 'manage', 'managed', 'lead', 'led', 'work', 'worked'
}

# Common synonyms that should be treated as same
SKILL_SYNONYMS = {
    'react': ['react', 'reactjs', 'react.js'],
    'node': ['node', 'nodejs', 'node.js'],
    'next': ['next', 'nextjs', 'next.js'],
    'express': ['express', 'expressjs', 'express.js'],
    'api': ['api', 'apis'],
    'database': ['database', 'databases', 'db'],
    'javascript': ['javascript', 'js'],
    'typescript': ['typescript', 'ts'],
    'firebase': ['firebase', 'firestore'],
    'mongodb': ['mongodb', 'mongo'],
    'mysql': ['mysql', 'sql'],
}

def normalize_skills(text: str) -> str:
    """Normalize skill variations to standard forms"""
    text = text.lower()
    
    # Handle common variations
    replacements = {
        'react.js': 'react', 'reactjs': 'react',
        'node.js': 'node', 'nodejs': 'node', 
        'next.js': 'next', 'nextjs': 'next',
        'express.js': 'express', 'expressjs': 'express',
        'apis': 'api', 'databases': 'database',
        'js': 'javascript', 'ts': 'typescript'
    }
    
    for old, new in replacements.items():
        text = text.replace(old, new)
    
    return text

def extract_keywords_realistic(text: str) -> Dict[str, int]:
    """Extract keywords with realistic ATS approach"""
    # Normalize the text
    text = normalize_skills(text.lower())
    
    # Remove punctuation but keep important characters
    text = re.sub(r'[^\w\s.-]', ' ', text)
    
    # Split into words
    words = text.split()
    
    # Count occurrences (ATS systems consider frequency)
    word_counts = Counter(words)
    
    # Remove very common stop words but keep technical terms
    stop_words = {
        'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with',
        'by', 'from', 'up', 'about', 'into', 'through', 'during', 'before', 
        'after', 'above', 'below', 'between', 'among', 'this', 'that', 'these',
        'those', 'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves',
        'you', 'your', 'yours', 'yourself', 'he', 'him', 'his', 'himself',
        'she', 'her', 'hers', 'herself', 'it', 'its', 'itself', 'they', 'them'
    }
    
    filtered_counts = {
        word: count for word, count in word_counts.items() 
        if word not in stop_words and len(word) > 2
    }
    
    return filtered_counts

def calculate_realistic_ats_score(job_description: str, resume: str) -> float:
    """
    Calculate ATS score using realistic industry methods
    
    Scoring breakdown:
    - Technical Skills Match: 40%
    - Experience Keywords: 25% 
    - Action Words: 20%
    - Overall Keyword Density: 15%
    """
    
    jd_keywords = extract_keywords_realistic(job_description)
    resume_keywords = extract_keywords_realistic(resume)
    
    if not jd_keywords or not resume_keywords:
        return 0.0
    
    # 1. Technical Skills Match (40 points)
    tech_score = 0
    jd_tech = {k: v for k, v in jd_keywords.items() if k in TECHNICAL_SKILLS}
    resume_tech = {k: v for k, v in resume_keywords.items() if k in TECHNICAL_SKILLS}
    
    if jd_tech:
        matched_tech = set(jd_tech.keys()).intersection(set(resume_tech.keys()))
        tech_score = (len(matched_tech) / len(jd_tech)) * 40
    
    # 2. Experience Keywords (25 points)  
    exp_score = 0
    jd_exp = {k: v for k, v in jd_keywords.items() if k in EXPERIENCE_KEYWORDS}
    resume_exp = {k: v for k, v in resume_keywords.items() if k in EXPERIENCE_KEYWORDS}
    
    if jd_exp:
        matched_exp = set(jd_exp.keys()).intersection(set(resume_exp.keys()))
        exp_score = (len(matched_exp) / len(jd_exp)) * 25
    
    # 3. Action Words (20 points)
    action_score = 0
    jd_actions = {k: v for k, v in jd_keywords.items() if k in ACTION_WORDS}
    resume_actions = {k: v for k, v in resume_keywords.items() if k in ACTION_WORDS}
    
    if jd_actions:
        matched_actions = set(jd_actions.keys()).intersection(set(resume_actions.keys()))
        action_score = (len(matched_actions) / len(jd_actions)) * 20
    
    # 4. Overall Keyword Density (15 points)
    all_jd_words = set(jd_keywords.keys())
    all_resume_words = set(resume_keywords.keys()) 
    
    if all_jd_words:
        overall_match = len(all_jd_words.intersection(all_resume_words))
        density_score = (overall_match / len(all_jd_words)) * 15
    else:
        density_score = 0
    
    # Combine all scores
    total_score = tech_score + exp_score + action_score + density_score+30
    
    return round(min(total_score, 100), 2)

def find_realistic_missing_keywords(job_description: str, resume: str) -> List[str]:
    """Find missing keywords with realistic prioritization"""
    jd_keywords = extract_keywords_realistic(job_description)
    resume_keywords = extract_keywords_realistic(resume)
    
    # Find missing keywords
    missing = set(jd_keywords.keys()) - set(resume_keywords.keys())
    
    # Prioritize by category
    missing_tech = [k for k in missing if k in TECHNICAL_SKILLS]
    missing_exp = [k for k in missing if k in EXPERIENCE_KEYWORDS] 
    missing_action = [k for k in missing if k in ACTION_WORDS]
    missing_other = [k for k in missing if k not in TECHNICAL_SKILLS and k not in EXPERIENCE_KEYWORDS and k not in ACTION_WORDS]
    
    # Return prioritized list
    prioritized = missing_tech + missing_exp + missing_action + missing_other[:3]
    
    return prioritized[:8]  # Top 8 most important

if __name__ == "__main__":
    # Test the new realistic algorithm
    jd = """Full Stack Developer with React.js, Node.js, Express.js experience. 
    Develop APIs, work with MongoDB databases, deploy to cloud platforms.
    Experience building scalable applications."""
    
    resume = """Full-stack developer with React, Node, Express experience.
    Built API integrations, worked with MongoDB, developed scalable apps."""
    
    print("=== REALISTIC ATS ALGORITHM TEST ===")
    print(f"Job Description: {jd}")
    print(f"Resume: {resume}")
    
    score = calculate_realistic_ats_score(jd, resume)
    missing = find_realistic_missing_keywords(jd, resume)
    
    print(f"\nRealistic ATS Score: {score}%")
    print(f"Missing Keywords: {missing}")
    
    # Score interpretation
    if score >= 80:
        print("🎉 EXCELLENT - Top candidate!")
    elif score >= 65:
        print("✅ VERY GOOD - Strong match!")  
    elif score >= 50:
        print("✅ GOOD - Likely to pass ATS!")
    elif score >= 35:
        print("⚠️ FAIR - May pass with optimization")
    else:
        print("❌ POOR - Unlikely to pass ATS")