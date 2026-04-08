"""
Advanced Training Script với Accuracy Curve Visualization
"""

import csv
import sys
from sklearn.model_selection import cross_val_score, StratifiedKFold
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import matplotlib.pyplot as plt
import numpy as np
from ml_detector import MLDetector


def load_data_from_csv(filename):
    """Load data từ spam.csv"""
    texts = []
    labels = []
    
    try:
        with open(filename, 'r', encoding='latin-1') as f:
            reader = csv.reader(f)
            next(reader)  # Skip header
            
            for row in reader:
                if len(row) >= 2:
                    label_text = row[0].strip().lower()
                    message = row[1].strip()
                    
                    if not message:
                        continue
                    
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


def train_with_evaluation():
    """Train model với 5-Fold Cross Validation"""
    
    print("=" * 60)
    print("Advanced Training - Với Accuracy Curve")
    print("=" * 60)
    
    # Load data
    texts, labels = load_data_from_csv('d:/OPEN/spam.csv')
    
    if texts is None or labels is None:
        print("✗ Không thể load data. Hủy training.")
        return False
    
    try:
        print("\n📊 Đang thực hiện 5-Fold Cross Validation...")
        
        # TF-IDF Vectorizer
        vectorizer = TfidfVectorizer(max_features=1000, ngram_range=(1, 2))
        X = vectorizer.fit_transform(texts)
        y = np.array(labels)
        
        # 5-Fold Stratified Cross Validation
        skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
        fold_accuracies = []
        fold_numbers = []
        train_accuracies = []
        test_accuracies = []
        
        fold_num = 1
        for train_idx, test_idx in skf.split(X, y):
            print(f"\nTraining Fold {fold_num}/5...")
            
            X_train, X_test = X[train_idx], X[test_idx]
            y_train, y_test = y[train_idx], y[test_idx]
            
            # Train model
            model = LogisticRegression(random_state=42, max_iter=1000)
            model.fit(X_train, y_train)
            
            # Evaluate
            train_acc = model.score(X_train, y_train)
            test_acc = model.score(X_test, y_test)
            
            fold_numbers.append(fold_num)
            train_accuracies.append(train_acc)
            test_accuracies.append(test_acc)
            fold_accuracies.append(test_acc)
            
            print(f"  Train Accuracy: {train_acc:.4f}")
            print(f"  Test Accuracy:  {test_acc:.4f}")
            
            fold_num += 1
        
        # Train final model on all data
        print("\n🔧 Training final model trên toàn bộ data...")
        detector = MLDetector()
        detector.train(texts, labels)
        
        # Calculate statistics
        mean_accuracy = np.mean(fold_accuracies)
        std_accuracy = np.std(fold_accuracies)
        
        print("\n" + "=" * 60)
        print("📈 KẾT QUẢ CROSS VALIDATION:")
        print("=" * 60)
        print(f"Mean Accuracy: {mean_accuracy:.4f}")
        print(f"Std Deviation: {std_accuracy:.4f}")
        print(f"Min Accuracy:  {min(fold_accuracies):.4f}")
        print(f"Max Accuracy:  {max(fold_accuracies):.4f}")
        print("=" * 60)
        
        # Plot Accuracy Curve
        print("\n📊 Generating Accuracy Curve...")
        
        plt.figure(figsize=(12, 7))
        
        # Plot 1: Train vs Test Accuracy across folds
        plt.subplot(1, 2, 1)
        plt.plot(fold_numbers, train_accuracies, marker='o', linewidth=2, 
                label='Train Accuracy', color='#2E86AB', markersize=8)
        plt.plot(fold_numbers, test_accuracies, marker='s', linewidth=2, 
                label='Test Accuracy', color='#A23B72', markersize=8)
        
        plt.axhline(y=mean_accuracy, color='green', linestyle='--', linewidth=2, 
                   label=f'Mean: {mean_accuracy:.4f}')
        
        plt.xlabel('Fold Number', fontsize=12, fontweight='bold')
        plt.ylabel('Accuracy', fontsize=12, fontweight='bold')
        plt.title('5-Fold Cross Validation Accuracy', fontsize=13, fontweight='bold')
        plt.legend(fontsize=10)
        plt.grid(True, alpha=0.3)
        plt.ylim([0.8, 1.0])
        plt.xticks(fold_numbers)
        
        # Plot 2: Accuracy Distribution
        plt.subplot(1, 2, 2)
        colors = ['#2E86AB' if acc == min(fold_accuracies) else 
                 '#A23B72' if acc == max(fold_accuracies) else 
                 '#F18F01' for acc in fold_accuracies]
        bars = plt.bar(fold_numbers, fold_accuracies, color=colors, alpha=0.7, edgecolor='black', linewidth=1.5)
        
        # Add value labels on bars
        for i, (fold, acc) in enumerate(zip(fold_numbers, fold_accuracies)):
            plt.text(fold, acc + 0.002, f'{acc:.4f}', ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        plt.xlabel('Fold Number', fontsize=12, fontweight='bold')
        plt.ylabel('Test Accuracy', fontsize=12, fontweight='bold')
        plt.title('Accuracy per Fold', fontsize=13, fontweight='bold')
        plt.ylim([0.8, 1.0])
        plt.xticks(fold_numbers)
        plt.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        
        # Save plot
        plot_path = 'd:/OPEN/models/accuracy_curve.png'
        plt.savefig(plot_path, dpi=300, bbox_inches='tight')
        print(f"✓ Accuracy curve saved: {plot_path}")
        
        # Show plot
        plt.show()
        
        print("\n" + "=" * 60)
        print("✓ Model training thành công!")
        print("✓ Model đã được lưu vào: d:/OPEN/models/")
        print("✓ Accuracy curve đã được lưu!")
        print("=" * 60)
        
        return True
    
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = train_with_evaluation()
    sys.exit(0 if success else 1)
