"""
Tài liệu API - Sử dụng các module trong code riêng của bạn
"""

# =======================
# 1. NLP PREPROCESSING
# =======================

from nlp_preprocessing import NLPPreprocessor

# Khởi tạo
preprocessor = NLPPreprocessor()

# Sử dụng
text = "Xin chào! Hôm nay thời tiết rất đẹp."

# Phương pháp 1: Trả về danh sách token
tokens = preprocessor.preprocess(text)
print(tokens)  # ['xin', 'chào', 'hôm', 'nay', 'thời', 'tiết', 'đẹp']

# Phương pháp 2: Trả về chuỗi
processed_text = preprocessor.preprocess_to_string(text)
print(processed_text)  # "xin chào hôm nay thời tiết đẹp"


# =======================
# 2. RULE-BASED DETECTION
# =======================

from rule_based_detector import RuleBasedDetector

# Khởi tạo
detector = RuleBasedDetector()

# Phát hiện
text = "Chúc mừng bạn trúng thưởng! Xác minh tài khoản ngay."
result = detector.detect(text)

# Kết quả
print(result)
# {
#     'is_scam': True,
#     'confidence': 0.45,
#     'keywords_found': ['trúng thưởng', 'xác minh'],
#     'score': 5,
#     'label': 'Scam'
# }

# Truy cập thông tin
if result['is_scam']:
    print(f"Phát hiện lừa đảo với điểm {result['score']}")
    print(f"Từ khóa: {', '.join(result['keywords_found'])}")

# Thay đổi ngưỡng (mặc định = 3)
detector.threshold = 5  # Chỉ xác định là lừa đảo khi score >= 5

# Thêm/sửa từ khóa
detector.scam_keywords['từ khóa mới'] = 3  # Thêm từ khóa với điểm 3

# Lấy thông tin về từ khóa
print(len(detector.scam_keywords))  # Số lượng từ khóa


# =======================
# 3. ML DETECTION
# =======================

from ml_detector import MLDetector
from sample_data import get_sample_training_data

# Khởi tạo
ml_detector = MLDetector()

# CÁCH 1: Sử dụng mô hình đã huấn luyện
if ml_detector.load_model():
    result = ml_detector.detect("Chúc mừng bạn trúng thưởng!")
    print(result)
    # {
    #     'is_scam': True,
    #     'probability': 0.95,
    #     'confidence': 0.95,
    #     'label': 'Scam'
    # }

# CÁCH 2: Huấn luyện mô hình mới
texts, labels = get_sample_training_data()
# texts: danh sách các tin nhắn
# labels: danh sách nhãn (0 = Not Scam, 1 = Scam)

ml_detector.train(texts, labels)

# Dự đoán
result = ml_detector.detect("Chúc mừng bạn trúng thưởng!")
print(result)

# Truy cập thông tin
if result['is_scam']:
    prob = result['probability']
    print(f"Xác suất lừa đảo: {prob:.1%}")
    print(f"Độ tin cậy: {result['confidence']:.1%}")

# Lưu mô hình
ml_detector.save_model()  # Lưu tự động khi huấn luyện

# Lưu thủ công
ml_detector.model_path = '/path/to/custom/location'
ml_detector.save_model()


# =======================
# 4. COMBINED USAGE
# =======================

from nlp_preprocessing import NLPPreprocessor
from rule_based_detector import RuleBasedDetector
from ml_detector import MLDetector

def analyze_text(text):
    """Phân tích văn bản sử dụng cả hai phương pháp"""
    
    # Tiền xử lý
    preprocessor = NLPPreprocessor()
    processed = preprocessor.preprocess_to_string(text)
    
    # Rule-based
    rule_detector = RuleBasedDetector()
    rule_result = rule_detector.detect(text)
    
    # ML
    ml_detector = MLDetector()
    ml_detector.load_model()  # Hoặc huấn luyện
    ml_result = ml_detector.detect(processed)
    
    # Kết hợp kết quả
    return {
        'original_text': text,
        'processed_text': processed,
        'rule_based': rule_result,
        'ml': ml_result,
        'both_agree': rule_result['is_scam'] == ml_result['is_scam'],
        'final_decision': 'SCAM' if (rule_result['is_scam'] and ml_result['is_scam']) else 'SAFE'
    }

# Sử dụng
result = analyze_text("Chúc mừng bạn trúng thưởng! Hãy click vào đây.")
print(f"Final Decision: {result['final_decision']}")


# =======================
# 5. SAMPLE DATA
# =======================

from sample_data import get_sample_training_data

# Lấy dữ liệu mẫu
texts, labels = get_sample_training_data()

# Thống kê
scam_count = sum(labels)
safe_count = len(labels) - scam_count

print(f"Total samples: {len(texts)}")
print(f"Scam samples: {scam_count}")
print(f"Safe samples: {safe_count}")

# Thêm dữ liệu của riêng bạn
my_texts = texts + ["Dữ liệu mới 1", "Dữ liệu mới 2"]
my_labels = labels + [1, 0]

# Huấn luyện với dữ liệu kết hợp
ml_detector.train(my_texts, my_labels)


# =======================
# 6. ERROR HANDLING
# =======================

result = ml_detector.detect("Some text")

if 'error' in result:
    print(f"Lỗi: {result['error']}")
    # Xử lý lỗi
else:
    print(f"Kết quả: {result['label']}")


# =======================
# 7. BATCH PROCESSING
# =======================

texts_to_check = [
    "Chúc mừng bạn trúng thưởng!",
    "Hôm nay thời tiết đẹp.",
    "Xác minh tài khoản ngay lập tức.",
]

results = []
for text in texts_to_check:
    preprocessor = NLPPreprocessor()
    rule_detector = RuleBasedDetector()
    ml_detector = MLDetector()
    
    processed = preprocessor.preprocess_to_string(text)
    rule_result = rule_detector.detect(text)
    ml_result = ml_detector.detect(processed)
    
    results.append({
        'text': text,
        'rule_based_label': rule_result['label'],
        'ml_label': ml_result['label'],
        'agreement': rule_result['is_scam'] == ml_result['is_scam']
    })

for r in results:
    print(f"Text: {r['text']}")
    print(f"  Rule-based: {r['rule_based_label']}, ML: {r['ml_label']}, Agreement: {r['agreement']}")
    print()
