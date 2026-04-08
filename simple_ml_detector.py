"""
Alternative ML Detector - No scikit-learn required
Uses Simple Naive Bayes implementation
"""

import pickle
import os
import math
from collections import defaultdict


class SimpleMLDetector:
    """Scam detection using Simple Naive Bayes (no scikit-learn)"""
    
    def __init__(self):
        """Initialize"""
        self.is_trained = False
        self.class_probs = {}
        self.word_probs = {}
        self.vocab = set()
        self.model_path = 'd:/OPEN/models'
        self.word_counts = defaultdict(lambda: defaultdict(int))
        self.class_counts = defaultdict(int)
        
        # Create models directory if not exists
        if not os.path.exists(self.model_path):
            os.makedirs(self.model_path)
    
    def _preprocess_text(self, text):
        """Split text into words"""
        # Lowercase and split
        words = text.lower().split()
        # Remove basic punctuation
        words = [''.join(c for c in word if c.isalnum()) for word in words]
        words = [w for w in words if w]  # Remove empty
        return words
    
    def train(self, texts, labels):
        """
        Train Naive Bayes model
        
        Args:
            texts: list of text samples
            labels: list of binary labels (0: Not Scam, 1: Scam)
        """
        # Count words and classes
        for text, label in zip(texts, labels):
            words = self._preprocess_text(text)
            self.class_counts[label] += 1
            
            for word in words:
                self.vocab.add(word)
                self.word_counts[label][word] += 1
        
        # Calculate class probabilities
        total = sum(self.class_counts.values())
        for label in self.class_counts:
            self.class_probs[label] = self.class_counts[label] / total
        
        # Calculate word probabilities for each class
        for label in self.word_counts:
            self.word_probs[label] = {}
            total_words = sum(self.word_counts[label].values())
            
            for word in self.vocab:
                # Laplace smoothing
                count = self.word_counts[label].get(word, 0)
                self.word_probs[label][word] = (count + 1) / (total_words + len(self.vocab))
        
        self.is_trained = True
        self.save_model()
    
    def detect(self, text):
        """
        Detect scam
        
        Returns:
            {
                'is_scam': bool,
                'probability': float (0-1),
                'confidence': float,
                'label': str
            }
        """
        if not self.is_trained:
            return {
                'is_scam': False,
                'probability': 0.0,
                'confidence': 0.0,
                'label': 'Not Scam (Model not trained)',
                'error': 'Model not trained'
            }
        
        try:
            words = self._preprocess_text(text)
            
            # Calculate log probability for each class
            scores = {}
            
            for label in self.class_probs:
                # Log of class probability
                score = math.log(self.class_probs[label])
                
                # Add log of word probabilities
                for word in words:
                    if word in self.word_probs[label]:
                        score += math.log(self.word_probs[label][word])
                    else:
                        # Laplace smoothing for unknown words
                        vocab_size = len(self.vocab)
                        total_words = sum(self.word_counts[label].values())
                        score += math.log(1 / (total_words + vocab_size))
                
                scores[label] = score
            
            # Choose class with highest score
            scam_score = scores.get(1, scores.get(0, 0))
            safe_score = scores.get(0, scores.get(1, 0))
            
            # Convert log scores to probabilities
            max_score = max(scam_score, safe_score)
            scam_prob = math.exp(scam_score - max_score)
            safe_prob = math.exp(safe_score - max_score)
            
            total = scam_prob + safe_prob
            scam_probability = scam_prob / total
            
            # Calculate confidence
            confidence = max(scam_probability, 1 - scam_probability)
            
            prediction = 1 if scam_probability > 0.5 else 0
            
            return {
                'is_scam': bool(prediction),
                'probability': float(scam_probability),
                'confidence': float(confidence),
                'label': 'Scam' if prediction == 1 else 'Not Scam'
            }
        except Exception as e:
            return {
                'is_scam': False,
                'probability': 0.0,
                'confidence': 0.0,
                'label': 'Error',
                'error': str(e)
            }
    
    def save_model(self):
        """Save model"""
        try:
            model_data = {
                'class_probs': self.class_probs,
                'word_probs': self.word_probs,
                'vocab': self.vocab,
                'class_counts': self.class_counts
            }
            
            with open(f'{self.model_path}/simple_model.pkl', 'wb') as f:
                pickle.dump(model_data, f)
        except Exception as e:
            print(f"Error saving model: {e}")
    
    def load_model(self):
        """Load model"""
        try:
            with open(f'{self.model_path}/simple_model.pkl', 'rb') as f:
                model_data = pickle.load(f)
            
            self.class_probs = model_data['class_probs']
            self.word_probs = model_data['word_probs']
            self.vocab = model_data['vocab']
            self.class_counts = model_data['class_counts']
            self.is_trained = True
            return True
        except Exception as e:
            print(f"Error loading model: {e}")
            return False
