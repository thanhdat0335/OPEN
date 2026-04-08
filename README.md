# Scam Detection Tool MVP

🛡️ **Công cụ phát hiện nội dung lừa đảo trực tuyến sử dụng Rule-based và Machine Learning**

## 📋 Tổng quan

Đây là một ứng dụng MVP (Minimum Viable Product) để phát hiện nội dung lừa đảo, so sánh hai phương pháp:
- **Rule-based Detection**: Sử dụng danh sách từ khóa và luật định sẵn
- **ML Detection**: Sử dụng Logistic Regression với TF-IDF vectorization

Ứng dụng được xây dựng bằng **Streamlit** với giao diện trực quan, dễ sử dụng.

## 🎯 Mục tiêu

- ✅ Phát hiện nội dung lừa đảo trong tin nhắn, email, bài đăng
- ✅ So sánh hai phương pháp khác nhau
- ✅ Cung cấp giải thích rõ ràng (từ khóa, xác suất)
- ✅ Demo và báo cáo học thuật

## 🏗️ Kiến trúc hệ thống

```
┌─────────────────┐
│  User Input     │
└────────┬────────┘
         │
┌────────▼────────────────┐
│  NLP Preprocessing      │
│  - Chữ thường           │
│  - Tokenization         │
│  - Loại bỏ stopwords    │
└────────┬────────────────┘
         │
    ┌────┴────┐
    │          │
┌───▼──────┐ ┌─▼──────────────┐
│ Rule-    │ │ ML (LogReg)     │
│ based    │ │ - TF-IDF        │
│ Detector │ │ - Logistic Reg  │
└───┬──────┘ └─┬──────────────┘
    │          │
    └────┬─────┘
         │
    ┌────▼────────┐
    │ Result      │
    │ Display &   │
    │ Comparison  │
    └─────────────┘
```

## 📊 Các thành phần

### 1. **nlp_preprocessing.py**
- Tiền xử lý văn bản
- Lowercase, remove special chars, tokenize, remove stopwords
- Sử dụng NLTK

### 2. **rule_based_detector.py**
- Danh sách 30+ từ khóa lừa đảo
- Gán điểm cho từng từ khóa
- Ngưỡng quyết định: 3 điểm

### 3. **ml_detector.py**
- TF-IDF vectorizer
- Logistic Regression model
- Tính xác suất lừa đảo
- Lưu/tải mô hình

### 4. **sample_data.py**
- 15 mẫu Scam + 10 mẫu Safe
- Dùng cho huấn luyện mô hình

### 5. **app.py**
- Giao diện Streamlit
- Layout 2 cột cho so sánh
- Metrics, charts, data display

## 🚀 Cài đặt nhanh

### Yêu cầu
- Python 3.8+
- pip

### Bước 1: Cài đặt dependencies
```bash
pip install -r requirements.txt
```

### Bước 2: Chạy ứng dụng
```bash
streamlit run app.py
```

### Bước 3: Mở trình duyệt
Truy cập `http://localhost:8501`

## 💡 Ví dụ sử dụng

### Ví dụ 1: Nội dung Scam
**Input:**
```
Chúc mừng! Bạn đã trúng thưởng 1 triệu đồng. 
Hãy click vào đây để xác minh tài khoản ngay!
```

**Kết quả:**
- **Rule-based**: Scam (Điểm: 7)
  - Từ khóa: "trúng thưởng" (+3), "xác minh" (+2), "click vào đây" (+2)
- **ML**: Scam (Xác suất: 95%)

---

### Ví dụ 2: Nội dung bình thường
**Input:**
```
Chúc buổi sáng bạn. Hôm nay thời tiết rất đẹp.
Chúng ta có thể gặp nhau vào cuối tuần không?
```

**Kết quả:**
- **Rule-based**: Not Scam (Điểm: 0)
- **ML**: Not Scam (Xác suất: 5%)

---

### Ví dụ 3: Nội dung không chắc
**Input:**
```
Xin chào, tôi là người quản lý hỗ trợ khách hàng.
Chúng tôi cần cập nhật thông tin của bạn.
```

**Kết quả:**
- **Rule-based**: Scam (Điểm: 3)
- **ML**: Not Scam (Xác suất: 40%)
- **Kết luận**: ⚠️ Không chắc chắn, cần xem xét kỹ lưỡng

## 📈 Đặc điểm từng phương pháp

| Tiêu chí | Rule-based | ML (LogReg) |
|----------|-----------|-----------|
| **Thời gian training** | N/A | ~10ms |
| **Tốc độ dự đoán** | Rất nhanh ⚡ | Rất nhanh ⚡ |
| **Phụ thuộc dữ liệu** | Không | Có |
| **Giải thích** | Rõ ràng 📝 | Xác suất 📊 |
| **Độ chính xác** | Trung bình | Cao (phụ thuộc dữ liệu) |
| **Dễ cập nhật** | Dễ | Khó |
| **Phát hiện mới** | Nếu có từ khóa | Có thể |

## 🔧 Cấu hình

### Thay đổi ngưỡng Rule-based
File: `rule_based_detector.py`
```python
self.threshold = 3  # Thay đổi giá trị này
```

### Thêm từ khóa mới
```python
self.scam_keywords = {
    'từ khóa mới': 2,
    ...
}
```

### Huấn luyện lại ML model
```python
texts, labels = [your_data]  # 0 = Not Scam, 1 = Scam
ml_detector.train(texts, labels)
```

## 📝 Từ khóa lừa đảo phổ biến

**Tiền tệ:**
- chuyển khoản, chuyển tiền, tài khoản ngân hàng, mã pin, mật khẩu

**Xác thực:**
- xác minh, xác nhận, cập nhật thông tin, kiểm tra tài khoản, bảo mật

**Giải thưởng:**
- trúng thưởng, giải thưởng, quà tặng, may mắn, đã được chọn

**Khẩn cấp:**
- khẩn cấp, ngay lập tức, vội vàng, hãy nhanh, không thể chậm

**Liên kết:**
- click vào đây, nhấp vào, đường dẫn, tải ứng dụng, cài đặt phần mềm

**Danh tính:**
- cơ sở dữ liệu, quản lý, hỗ trợ khách hàng, ban quản lý

## 📚 Công nghệ sử dụng

- **Frontend**: Streamlit
- **NLP**: NLTK
- **ML Framework**: Scikit-learn
- **Algorithm**: Logistic Regression
- **Vectorization**: TF-IDF
- **Language**: Python 3.8+

## 🔐 Bảo mật & Quyền riêng tư

- ✅ Không lưu trữ dữ liệu người dùng
- ✅ Xử lý cục bộ (local processing)
- ✅ Không có kết nối internet cho dữ liệu
- ✅ Open source

## 🎓 Học tập & Nghiên cứu

Dự án này phù hợp cho:
- 🎯 Bài tập lớp học
- 📊 Báo cáo khoa học
- 🔬 Nghiên cứu NLP
- 💼 Demo các công nghệ

## 🚀 Mở rộng tương lai

- [ ] Hỗ trợ tiếng Anh, Trung Quốc, ...
- [ ] Deep Learning models (LSTM, BERT)
- [ ] API REST
- [ ] Dashboard thống kê
- [ ] Phân tích cảm xúc
- [ ] Multimodal (hình ảnh, video)
- [ ] Real-time detection

## 📞 Liên hệ & Hỗ trợ

Nếu có câu hỏi hoặc ghi nhận lỗi, vui lòng tạo issue.

## 📄 Giấy phép

Open source - Tự do sử dụng, sửa đổi, phân phối cho mục đích học tập và nghiên cứu.

---

**Made with ❤️ for Scam Detection Research**
