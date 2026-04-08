# Hướng dẫn triển khai Scam Detection Tool MVP

## Yêu cầu hệ thống
- Python 3.8 hoặc cao hơn
- pip (trình quản lý gói Python)

## Bước 1: Cài đặt Python

### Windows:
1. Tải Python từ https://www.python.org/downloads/
2. Chạy trình cài đặt
3. **Quan trọng:** Tích chọn "Add Python to PATH"
4. Hoàn thành cài đặt
5. Restart máy tính

### Xác nhận cài đặt:
```powershell
python --version
```

## Bước 2: Cài đặt Dependencies

Mở PowerShell trong thư mục dự án và chạy:

```powershell
python -m pip install -r requirements.txt
```

Hoặc cài đặt từng thư viện:

```powershell
python -m pip install streamlit nltk scikit-learn pandas numpy
```

## Bước 3: Chạy Ứng dụng

```powershell
streamlit run app.py
```

Ứng dụng sẽ mở ở địa chỉ: `http://localhost:8501`

## Cấu trúc dự án

```
OPEN/
├── app.py                    # Ứng dụng Streamlit chính
├── nlp_preprocessing.py      # Module tiền xử lý NLP
├── rule_based_detector.py    # Module phát hiện luật định
├── ml_detector.py            # Module phát hiện học máy
├── sample_data.py            # Dữ liệu mẫu cho huấn luyện
├── requirements.txt          # Danh sách dependencies
└── models/                   # Thư mục lưu mô hình (tự động tạo)
    ├── model.pkl
    └── vectorizer.pkl
```

## Các tính năng chính

### 1. Phương pháp Luật định (Rule-based)
- Tìm kiếm 30+ từ khóa lừa đảo phổ biến
- Gán điểm cho từng từ khóa
- Xác định là lừa đảo nếu tổng điểm ≥ 3

### 2. Phương pháp Học máy (ML)
- Sử dụng TF-IDF vectorization
- Mô hình Logistic Regression
- Tính xác suất lừa đảo (0-100%)
- Huấn luyện tự động lần đầu tiên chạy

### 3. Tiền xử lý NLP
- Chuyển chữ thường
- Loại bỏ ký tự đặc biệt
- Tokenization (tách từ)
- Loại bỏ stopwords tiếng Việt

## Sử dụng ứng dụng

1. **Nhập nội dung:** Sao chép hoặc gõ tin nhắn/email/bài đăng cần kiểm tra
2. **Nhấn "Phân tích":** Xử lý bằng cả hai phương pháp
3. **Xem kết quả:**
   - Kết luận của từng phương pháp (Scam / Not Scam)
   - Độ tin cậy
   - Từ khóa nghi vấn phát hiện được (Rule-based)
   - Xác suất lừa đảo (ML)
4. **So sánh:** Xem bảng so sánh hai phương pháp

## Mở rộng hệ thống

### Thêm từ khóa Rule-based:
Chỉnh sửa file `rule_based_detector.py`, thêm vào `scam_keywords`:

```python
self.scam_keywords = {
    'từ khóa mới': 2,  # score = 2
    ...
}
```

### Huấn luyện lại mô hình ML:
Chuẩn bị dữ liệu trong `sample_data.py` và chạy lại ứng dụng:

```python
texts, labels = get_sample_training_data()
# 0 = Not Scam, 1 = Scam
```

### Tùy chỉnh giao diện:
Chỉnh sửa phần CSS và layout trong `app.py` (phần `st.markdown("""<style>...`)

## Troubleshooting

### Lỗi: "streamlit not found"
```powershell
python -m streamlit run app.py
```

### Lỗi: "NLTK data not found"
Ứng dụng sẽ tự động download dữ liệu NLTK cần thiết khi khởi động lần đầu.

### Lỗi: "Model file not found"
Mô hình sẽ tự động được huấn luyện khi khởi động lần đầu.

## Tính năng tương lai

- [ ] Hỗ trợ nhiều ngôn ngữ
- [ ] Dashboard thống kê
- [ ] API REST
- [ ] Mô hình Deep Learning (LSTM, BERT)
- [ ] Phân tích cảm xúc
- [ ] Lịch sử phân tích
- [ ] Xuất báo cáo PDF

## Tác giả
Phát triển với mục đích học tập và nghiên cứu.

---
**Ghi chú:** Dữ liệu người dùng không được lưu trữ. Ứng dụng chỉ xử lý và hiển thị kết quả.
