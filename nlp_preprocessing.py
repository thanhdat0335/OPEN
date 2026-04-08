"""
NLP Preprocessing Module
Text preprocessing for input analysis
"""

import re

# English stopwords (common words to remove)
ENGLISH_STOPWORDS = {
    'and', 'or', 'but', 'because', 'if', 'then', 'when', 'like', 'to', 'the', 'a', 'an',
    'in', 'on', 'at', 'by', 'with', 'from', 'for', 'of', 'is', 'are', 'am', 'was', 'were',
    'be', 'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
    'could', 'should', 'may', 'might', 'must', 'can', 'shall', 'i', 'you', 'he', 'she',
    'it', 'we', 'they', 'me', 'him', 'her', 'us', 'them', 'this', 'that', 'these', 'those',
    'what', 'which', 'who', 'where', 'why', 'how', 'all', 'each', 'every', 'both', 'few',
    'more', 'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'same', 'so', 'than',
    'too', 'very', 'just', 'as', 'as', 'also', 'up', 'out', 'there', 'here', 'my', 'your',
}


class NLPPreprocessor:
    """NLP text preprocessing"""
    
    def __init__(self):
        self.stop_words = ENGLISH_STOPWORDS
        
    def preprocess(self, text):
        """
        Text preprocessing
        - Convert to lowercase
        - Remove special characters
        - Tokenization
        - Remove stopwords
        """
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters (keep alphanumeric and spaces)
        text = re.sub(r'[^a-z0-9\s]', '', text)
        
        # Simple tokenization (split by whitespace)
        tokens = text.split()
        
        # Remove stopwords and empty tokens
        filtered_tokens = [word for word in tokens if word not in self.stop_words and len(word) > 0]
        
        return filtered_tokens
    
    def preprocess_to_string(self, text):
        """Return preprocessed text as string"""
        tokens = self.preprocess(text)
        return ' '.join(tokens)
