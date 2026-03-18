from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_match_score(resume_text: str, job_description_text: str) -> dict:
    """
    Calculates the Cosine Similarity between the cleaned resume text
    and the cleaned job description text using TF-IDF vectorization.
    """
    if not resume_text or not job_description_text:
        return {
            "match_percentage": 0.0,
            "fit_category": "Not Fit - Empty Input"
        }

    documents = [resume_text, job_description_text]
    
    vectorizer = TfidfVectorizer()
    try:
         tfidf_matrix = vectorizer.fit_transform(documents)
    except ValueError:
        # Happens if vocab is completely empty after stopword removal
         return {
            "match_percentage": 0.0,
            "fit_category": "Not Fit - No Vocabulary Match"
        }

    # cosine_similarity output is a matrix [[1.0, score], [score, 1.0]]
    similarity_matrix = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    score = similarity_matrix[0][0]
    
    percentage = round(score * 100, 2)
    
    if percentage >= 75:
        category = "Strong Fit"
    elif percentage >= 50:
        category = "Moderate Fit"
    else:
        category = "Not Fit"
        
    return {
        "match_percentage": percentage,
        "fit_category": category
    }
