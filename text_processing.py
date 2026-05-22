# text_processing.py
import re
import string

def clean_raw_text(raw_text: str) -> str:
    """Scrubs messy frontend text before passing to the NLP model."""
    
    # 1. Convert to lowercase
    text = raw_text.lower()
    
    # 2. Remove URLs (http/https/www)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    
    # 3. Remove punctuation
    # maketrans is highly optimized in C and much faster than regex for this
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # 4. Strip extra whitespace (squash multiple spaces into one)
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text