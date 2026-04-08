"""
Training script để train ML model sử dụng spam.csv
"""

import csv
import sys
from ml_detector import MLDetector


def load_data_from_csv(filename):
    """
    Load data từ spam.csv
    
    Returns:
        texts: list of text messages
        labels: list of labels (0: ham, 1: spam)
    """
    texts = []
    labels = []
    
    try:
        with open(filename, 'r', encoding='latin-1') as f:
            reader = csv.reader(f)
            # Skip header
            next(reader)
            
            for row in reader:
                if len(row) >= 2:
                    label_text = row[0].strip().lower()
                    message = row[1].strip()
                    
                    # Skip empty messages
                    if not message:
                        continue
                    
                    # Convert label: ham -> 0, spam -> 1
                    if label_text == 'ham':
                        labels.append(0)
                    elif label_text == 'spam':
                        labels.append(1)
                    else:
                        continue
                    
                    texts.append(message)
        
        print(f"✓ Loaded {len(texts)} messages from {filename}")
        print(f"  - Ham (0): {labels.count(0)}")
        print(f"  - Spam (1): {labels.count(1)}")
        
        return texts, labels
    
    except Exception as e:
        print(f"✗ Error loading data: {e}")
        return None, None


def train_model():
    """Train ML model using spam.csv data"""
    
    print("=" * 60)
    print("Training Model - Sử dụng spam.csv")
    print("=" * 60)
    
    # Load data
    texts, labels = load_data_from_csv('d:/OPEN/spam.csv')
    
    if texts is None or labels is None:
        print("✗ Không thể load data. Hủy training.")
        return False
    
    # Initialize and train model
    try:
        print("\nInitializing model...")
        detector = MLDetector()
        
        print("Training model (đây có thể mất vài phút)...")
        detector.train(texts, labels)
        
        print("\n" + "=" * 60)
        print("✓ Model training thành công!")
        print("✓ Model đã được lưu vào: d:/OPEN/models/")
        print("=" * 60)
        
        return True
    
    except Exception as e:
        print(f"\n✗ Error during training: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = train_model()
    sys.exit(0 if success else 1)
