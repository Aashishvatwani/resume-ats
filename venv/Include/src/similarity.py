from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity_score(text1, text2):
    # Clean the texts
    cleaned_text1 = clean_text(text1)
    cleaned_text2 = clean_text(text2)
    
    # Create a list of the documents
    documents = [cleaned_text1, cleaned_text2]
    
    # Create the TF-IDF vectorizer
    tfidf_vectorizer = TfidfVectorizer()
    
    # Generate the matrix of TF-IDF features
    tfidf_matrix = tfidf_vectorizer.fit_transform(documents)
    
    # Calculate the cosine similarity. It returns a matrix.
    # The value at [0, 1] is the similarity between the first and second document.
    similarity_matrix = cosine_similarity(tfidf_matrix)
    
    # Get the similarity score and convert to percentage
    score = similarity_matrix[0, 1] * 100
    
    return round(score, 2)

# Example Usage
score = calculate_similarity_score(job_description, resume_text)
print(f"The ATS match score is: {score}%")
# Output: The ATS match score is: 74.43%