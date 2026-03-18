import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

try:
    nltk.download('stopwords', quiet=True)
    nltk.download('wordnet', quiet=True)
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)
except Exception:
    pass

lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

def clean_text(text: str) -> str:
    """
    Cleans raw text by:
    1. Lowercasing
    2. Removing URLs, special characters, and numbers
    3. Lemmatization and stopword removal using NLTK
    """
    if not isinstance(text, str):
        return ""
        
    text = text.lower()
    
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'\S+@\S+', '', text)
    text = re.sub(r'[^a-z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    
    # Tokenize and lemmatize with NLTK
    try:
        tokens = word_tokenize(text)
        cleaned_tokens = [
            lemmatizer.lemmatize(token) 
            for token in tokens 
            if token not in stop_words and len(token) > 2
        ]
        return " ".join(cleaned_tokens)
    except LookupError:
        # Fallback if download fails
        tokens = text.split()
        cleaned_tokens = [t for t in tokens if len(t) > 2 and t not in stop_words]
        return " ".join(cleaned_tokens)
