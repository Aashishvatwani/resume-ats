import spacy
from spacy.lang.en.stop_words import STOP_WORDS
import string

# Load the spaCy model
nlp = spacy.load('en_core_web_sm')

def clean_text(text):
    # Create a spaCy doc
    doc = nlp(text.lower())
    
    # Create a list of tokens
    lemmatized_tokens = []
    for token in doc:
        if token.is_alpha and token.text not in STOP_WORDS and token.text not in string.punctuation:
            lemmatized_tokens.append(token.lemma_)
            
    return " ".join(lemmatized_tokens)

# Example Usage:
job_description = "We are looking for a Python developer with experience in Flask and SQL."
resume_text = "I am a skilled Python software developer. My experience includes working with Flask and SQL databases."

cleaned_jd = clean_text(job_description)
cleaned_resume = clean_text(resume_text)

print("Cleaned JD:", cleaned_jd)
# Output: Cleaned JD: look python developer experience flask sql
print("Cleaned Resume:", cleaned_resume)
# Output: Cleaned Resume: skilled python software developer experience include work flask sql database