# Scam Detection Tool (MVP)

## 1. Mục tiêu sản phẩm
Công cụ được xây dựng nhằm phát hiện nội dung lừa đảo trực tuyến và so sánh hai phương pháp:
- Phương pháp luật định (Rule-based)
- Phương pháp học máy sử dụng NLP và Logistic Regression

Sản phẩm ở mức **cơ bản – triển khai nhanh – phù hợp demo và báo cáo học thuật**.

---

## 2. Kiến trúc hệ thống tổng thể (MVP)

```
User
 ↓
Web Interface
 ↓
NLP Preprocessing
 ↓
Detection Engine
 ├─ Rule-based Module
 └─ ML Module (Logistic Regression)
 ↓
Result Display
```

---

## 3. Các thành phần chính

### 3.1 Web Interface
- Text box nhập nội dung (tin nhắn / email / bài đăng)
- Nút phân tích (Analyze)
- Hiển thị kết quả của hai phương pháp song song

---

### 3.2 NLP Preprocessing
- Chuyển chữ thường
- Tokenization
- Loại bỏ stopwords

Pipeline này được dùng chung cho cả Rule-based và ML nhằm đảm bảo tính công bằng khi so sánh.

---

### 3.3 Rule-based Detection Module
- Danh sách từ khóa lừa đảo (ví dụ: "trúng thưởng", "xác minh", "chuyển khoản")
- Luật đơn giản:
  - Nếu số lượng từ khóa nghi vấn ≥ ngưỡng → Scam

**Đầu ra**
- Nhãn: Scam / Not Scam
- Số từ khóa nghi vấn phát hiện được

---

### 3.4 Machine Learning Detection Module
- Vector hóa văn bản bằng TF-IDF
- Mô hình Logistic Regression (phân loại nhị phân)

**Đầu ra**
- Nhãn dự đoán
- Xác suất lừa đảo (%)

---

### 3.5 Result Display
- Hiển thị kết quả của từng phương pháp
- So sánh nhanh giữa Rule-based và ML

| Phương pháp | Kết quả | Độ tin cậy |
|------------|--------|------------|
| Rule-based | Scam / Not Scam | Trung bình |
| ML (LR) | Scam / Not Scam | Xác suất (%) |

---

## 4. Công nghệ sử dụng
- Giao diện: Streamlit
- NLP: NLTK
- Machine Learning: Scikit-learn
- Mô hình: Logistic Regression
- Dataset: SMS Spam / Email Scam Dataset

---

## 5. Phạm vi hệ thống
### Bao gồm
- Phân tích văn bản đơn lẻ
- So sánh hai phương pháp phát hiện lừa đảo

### Không bao gồm
- Deep Learning
- Dashboard phức tạp
- Hệ thống thời gian thực

---

## 6. Kết luận
Hệ thống MVP đáp ứng mục tiêu nghiên cứu bằng cách cung cấp một công cụ đơn giản, dễ triển khai, cho phép so sánh trực tiếp giữa phương pháp luật định và phương pháp học máy trong phát hiện nội dung lừa đảo trực tuyến.
