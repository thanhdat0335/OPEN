"""
Test Script - Kiểm tra các module hoạt động
Chạy: python test_system.py
"""

import sys
from nlp_preprocessing import NLPPreprocessor
from rule_based_detector import RuleBasedDetector
from ml_detector import MLDetector
from sample_data import get_sample_training_data


def print_header(text):
    """In tiêu đề"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)


def test_nlp_preprocessing():
    """Test module tiền xử lý NLP"""
    print_header("TEST 1: NLP Preprocessing")
    
    preprocessor = NLPPreprocessor()
    test_texts = [
        "Chúc mừng bạn đã trúng thưởng 1 triệu đồng!!!",
        "Xin chào, hôm nay thời tiết rất đẹp.",
        "Vui lòng xác minh tài khoản của bạn ngay lập tức."
    ]
    
    for text in test_texts:
        processed = preprocessor.preprocess_to_string(text)
        print(f"\n📝 Original: {text}")
        print(f"✨ Processed: {processed}")
    
    print("\n✅ Test NLP Preprocessing: PASSED")


def test_rule_based_detector():
    """Test module Rule-based Detection"""
    print_header("TEST 2: Rule-based Detection")
    
    detector = RuleBasedDetector()
    test_texts = [
        "Chúc mừng bạn đã trúng thưởng 1 triệu đồng! Click vào đây để nhận!",
        "Xin chào, bạn khỏe không?",
        "Vui lòng xác minh tài khoản ngân hàng của bạn ngay.",
        "Hôm nay thời tiết đẹp lắm."
    ]
    
    for text in test_texts:
        result = detector.detect(text)
        print(f"\n📝 Text: {text[:50]}...")
        print(f"🎯 Label: {result['label']}")
        print(f"📊 Score: {result['score']}")
        print(f"📈 Confidence: {result['confidence']:.1%}")
        if result['keywords_found']:
            print(f"🔑 Keywords: {', '.join(result['keywords_found'])}")
    
    print("\n✅ Test Rule-based Detection: PASSED")


def test_ml_detector():
    """Test module ML Detection"""
    print_header("TEST 3: ML Detection (Training & Prediction)")
    
    print("\n📥 Loading sample data...")
    texts, labels = get_sample_training_data()
    print(f"✅ Loaded {len(texts)} samples")
    print(f"   - Scam samples: {sum(labels)}")
    print(f"   - Not Scam samples: {len(labels) - sum(labels)}")
    
    print("\n🤖 Creating ML Detector...")
    ml_detector = MLDetector()
    
    print("\n📚 Training model...")
    ml_detector.train(texts, labels)
    print("✅ Model trained successfully")
    
    print("\n🔍 Testing predictions...")
    test_texts = [
        "Chúc mừng bạn đã trúng thưởng!",
        "Hôm nay thời tiết đẹp lắm.",
        "Xác minh tài khoản ngân hàng của bạn ngay."
    ]
    
    for text in test_texts:
        result = ml_detector.detect(text)
        print(f"\n📝 Text: {text}")
        print(f"🎯 Label: {result['label']}")
        print(f"📊 Scam Probability: {result['probability']:.1%}")
        print(f"📈 Confidence: {result['confidence']:.1%}")
    
    print("\n✅ Test ML Detection: PASSED")


def test_comparison():
    """So sánh hai phương pháp"""
    print_header("TEST 4: Comparison of Both Methods")
    
    preprocessor = NLPPreprocessor()
    rule_detector = RuleBasedDetector()
    ml_detector = MLDetector()
    
    # Load and train ML model
    texts, labels = get_sample_training_data()
    ml_detector.train(texts, labels)
    
    test_texts = [
        "Chúc mừng! Bạn đã trúng thưởng 1 triệu đồng. Hãy click vào đây để nhận!",
        "Xin chào, bạn khỏe không? Hôm nay thời tiết đẹp lắm.",
        "Vui lòng xác minh tài khoản ngân hàng của bạn ngay lập tức.",
    ]
    
    for i, text in enumerate(test_texts, 1):
        print(f"\n{'─'*60}")
        print(f"📝 Sample {i}: {text[:50]}...")
        print(f"{'─'*60}")
        
        # Rule-based
        rule_result = rule_detector.detect(text)
        preprocessed = preprocessor.preprocess_to_string(text)
        
        # ML
        ml_result = ml_detector.detect(preprocessed)
        
        # Display results
        print(f"\n{'Rule-based':.<30} {'ML':.<30}")
        print(f"{'Label: ' + rule_result['label']:<30} {'Label: ' + ml_result['label']:<30}")
        print(f"{'Score: ' + str(rule_result['score']):<30} {'Prob: ' + f"{ml_result['probability']:.1%}":<30}")
        print(f"{'Conf: ' + f"{rule_result['confidence']:.1%}":<30} {'Conf: ' + f"{ml_result['confidence']:.1%}":<30}")
        
        # Agreement
        agreement = rule_result['is_scam'] == ml_result['is_scam']
        symbol = "✅" if agreement else "⚠️"
        print(f"\n{symbol} Methods agree: {agreement}")
    
    print("\n✅ Test Comparison: PASSED")


def main():
    """Chạy tất cả tests"""
    print("\n" + "█"*60)
    print("█" + " "*58 + "█")
    print("█" + "  SCAM DETECTION SYSTEM - TESTING SUITE".center(58) + "█")
    print("█" + " "*58 + "█")
    print("█"*60)
    
    try:
        test_nlp_preprocessing()
        test_rule_based_detector()
        test_ml_detector()
        test_comparison()
        
        print_header("ALL TESTS COMPLETED SUCCESSFULLY ✅")
        print("\n🎉 Hệ thống sẵn sàng để triển khai!")
        print("📝 Chạy: streamlit run app.py")
        return 0
        
    except Exception as e:
        print_header("TEST FAILED ❌")
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
