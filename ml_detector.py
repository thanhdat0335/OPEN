"""
Machine Learning Detection Module
Phát hiện lừa đảo sử dụng Logistic Regression và TF-IDF
"""

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle
import os


class MLDetector:
    """Phát hiện lừa đảo sử dụng Machine Learning"""
    
    def __init__(self):
        """Khởi tạo vectorizer và mô hình"""
        self.vectorizer = TfidfVectorizer(max_features=1000, ngram_range=(1, 2))
        self.model = LogisticRegression(random_state=42, max_iter=1000)
        self.is_trained = False
        self.model_path = 'd:/OPEN/models'
        
        # Tạo thư mục models nếu chưa tồn tại
        if not os.path.exists(self.model_path):
            os.makedirs(self.model_path)
    
    def train(self, texts, labels):
        """
        Huấn luyện mô hình
        
        Args:
            texts: list of text samples
            labels: list of binary labels (0: Not Scam, 1: Scam)
        """
        # Vector hóa văn bản
        X = self.vectorizer.fit_transform(texts)
        
        # Huấn luyện mô hình
        self.model.fit(X, labels)
        self.is_trained = True
        
        # Lưu mô hình
        self.save_model()
    
    def detect(self, text):
        """
        Phát hiện lừa đảo
        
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
                'error': 'Model chưa được huấn luyện'
            }
        
        try:
            # Vector hóa văn bản
            X = self.vectorizer.transform([text])
            
            # Dự đoán
            prediction = self.model.predict(X)[0]
            probabilities = self.model.predict_proba(X)[0]
            
            # Xác suất của lớp 1 (Scam)
            scam_probability = probabilities[1]
            
            return {
                'is_scam': bool(prediction),
                'probability': float(scam_probability),
                'confidence': float(max(probabilities)),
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
        """Lưu mô hình và vectorizer"""
        try:
            with open(f'{self.model_path}/model.pkl', 'wb') as f:
                pickle.dump(self.model, f)
            
            with open(f'{self.model_path}/vectorizer.pkl', 'wb') as f:
                pickle.dump(self.vectorizer, f)
        except Exception as e:
            print(f"Lỗi khi lưu mô hình: {e}")
    
    def load_model(self):
        """Tải mô hình và vectorizer"""
        try:
            with open(f'{self.model_path}/model.pkl', 'rb') as f:
                self.model = pickle.load(f)
            
            with open(f'{self.model_path}/vectorizer.pkl', 'rb') as f:
                self.vectorizer = pickle.load(f)
            
            self.is_trained = True
            return True
        except Exception as e:
            print(f"Lỗi khi tải mô hình: {e}")
            return False
