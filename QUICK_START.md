# 🎬 QUICK START GUIDE - Hướng dẫn nhanh

## 5 Bước để chạy Scam Detection Tool

### 📥 BƯỚC 1: Cài đặt Python (nếu chưa có)

**Windows:**
1. Vào https://www.python.org/downloads/
2. Tải Python 3.10+ (khuyến nghị)
3. Chạy installer
4. ⭐ **QUAN TRỌNG:** Tick vào "Add Python to PATH"
5. Click Install
6. Restart máy tính

**Kiểm tra:**
```
Mở PowerShell/CMD gõ:
python --version
```
Nếu hiện phiên bản Python → Thành công ✅

---

### 📦 BƯỚC 2: Cài đặt Dependencies

**Mở PowerShell tại thư mục d:\OPEN**

```powershell
cd d:\OPEN
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

**Chờ cho đến khi xong (có thể mất 2-5 phút)**

---

### 🚀 BƯỚC 3: Chạy ứng dụng

```powershell
cd d:\OPEN
streamlit run app.py
```

**Hoặc nếu streamlit chưa được nhận dạng:**

```powershell
python -m streamlit run app.py
```

---

### 🌐 BƯỚC 4: Mở trình duyệt

Ứng dụng sẽ tự động mở hoặc truy cập:
```
http://localhost:8501
```

---

### ✅ BƯỚC 5: Sử dụng

1. 📝 Gõ nội dung cần kiểm tra vào text box
2. 🔍 Nhấn nút "🔍 Phân tích"
3. 📊 Xem kết quả từ 2 phương pháp
4. 🔄 So sánh độ tin cậy

---

## 🎯 Ví dụ thực tế

**Copy và dán các text này để test:**

### ✅ Ví dụ 1: Nội dung SCAM (sẽ được phát hiện)
```
Chúc mừng bạn! Bạn đã trúng thưởng 1 triệu đồng. 
Hãy click vào đây ngay để nhận giải thưởng. 
Vui lòng xác minh tài khoản ngân hàng của bạn.
```

**Kết quả mong đợi:**
- Rule-based: 🚨 SCAM (Điểm: 6-8)
- ML: 🚨 SCAM (Xác suất: 90%+)

---

### ✅ Ví dụ 2: Nội dung bình thường (SAFE)
```
Chào bạn, hôm nay thời tiết rất đẹp. 
Bạn có muốn đi uống cà phê với tôi vào cuối tuần không?
```

**Kết quả mong đợi:**
- Rule-based: ✅ NOT SCAM (Điểm: 0)
- ML: ✅ NOT SCAM (Xác suất: 10%-)

---

### ⚠️ Ví dụ 3: Nội dung không chắc
```
Xin chào, tôi là quản lý từ ngân hàng. 
Chúng tôi cần bạn cập nhật thông tin tài khoản.
```

**Kết quả mong đợi:**
- Rule-based: 🚨 SCAM (Điểm: 3-4)
- ML: ✅ NOT SCAM (Xác suất: 40%)
- **Kết luận:** ⚠️ Không chắc chắn, cần xem xét kỹ

---

## 🛠️ TROUBLESHOOTING - Giải quyết vấn đề

### ❌ Lỗi: "python is not recognized"
```
→ Python chưa cài hoặc không trong PATH
→ Giải pháp: Cài lại Python, chọn "Add to PATH"
```

### ❌ Lỗi: "streamlit not found"
```
→ Streamlit chưa cài
→ Giải pháp: 
  python -m pip install streamlit
```

### ❌ Lỗi: "No module named 'nltk'"
```
→ NLTK chưa cài
→ Giải pháp:
  python -m pip install nltk
```

### ❌ Lỗi: "Port 8501 is already in use"
```
→ Port bị chiếm bởi chương trình khác
→ Giải pháp:
  streamlit run app.py --server.port 8502
```

### ❌ Lỗi: "NLTK data not found"
```
→ Ứng dụng tự động download, chờ lần đầu
→ Hoặc chạy manual:
  python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

---

## 📊 Hiểu kết quả

### Rule-based Detection
```
📊 Điểm số: 0-100
🎯 Ngưỡng: 3
   Nếu Điểm ≥ 3 → SCAM
   Nếu Điểm < 3 → SAFE

📈 Độ tin cậy: (Điểm / Max_điểm) × 100%
```

### ML Detection
```
📊 Xác suất: 0-100%
   Nếu Xác suất ≥ 50% → SCAM
   Nếu Xác suất < 50% → SAFE

📈 Độ tin cậy: Max(xác suất)
```

### Kết luận cuối cùng
```
✅ SAFE:      Cả 2 phương pháp đều = SAFE
🚨 SCAM:      Cả 2 phương pháp đều = SCAM
⚠️ UNCERTAIN: 2 phương pháp khác nhau
```

---

## 🎮 Tính năng Streamlit

### Nút và chức năng
| Nút | Chức năng |
|-----|----------|
| 🔍 Phân tích | Chạy phân tích |
| 🗑️ Xóa | Xóa input |
| ℹ️ | Thông tin |

### Các section
| Section | Hiển thị |
|---------|---------|
| Rule-based | Từ khóa + Điểm |
| ML | Xác suất + Chart |
| So sánh | Bảng so sánh |
| Tiền xử lý | Văn bản sau xử lý |

---

## 🔧 Tùy chỉnh nhanh

### Thêm từ khóa lừa đảo
**File:** `rule_based_detector.py` (dòng ~20)
```python
self.scam_keywords = {
    'từ khóa mới': 2,  # Thêm dòng này
    ...
}
```
Lưu file → Reload ứng dụng

### Thay đổi ngưỡng
**File:** `rule_based_detector.py` (dòng ~30)
```python
self.threshold = 5  # Thay đổi từ 3 → 5
```

### Sửa màu sắc giao diện
**File:** `app.py` (dòng ~20-30)
Sửa phần CSS theo ý thích

---

## 📱 Dùng trên điện thoại (nâng cao)

**Nếu muốn dùng từ điện thoại cùng network:**

```powershell
# 1. Tìm IP máy tính
ipconfig

# 2. Chạy Streamlit
streamlit run app.py --server.address 0.0.0.0

# 3. Truy cập từ điện thoại
http://[IP_MÁY]:8501
```

---

## 📚 File nào để làm gì?

| File | Mục đích |
|------|---------|
| `app.py` | Ứng dụng chính - **Chạy file này** |
| `nlp_preprocessing.py` | Xử lý văn bản |
| `rule_based_detector.py` | Phát hiện luật định |
| `ml_detector.py` | Phát hiện ML |
| `sample_data.py` | Dữ liệu huấn luyện |
| `test_system.py` | Kiểm tra hệ thống |
| `requirements.txt` | Danh sách thư viện |

---

## ✨ Tips & Tricks

### 1. Chạy không xóa lịch sử
Không bấm nút "Xóa", cách nhập mới sẽ tự thay thế

### 2. Copy-paste nhanh
Ctrl+A → Copy → Paste vào text box

### 3. Kiểm tra từ khóa
Mở `rule_based_detector.py` để xem danh sách từ khóa

### 4. Hiểu tiền xử lý
Mở section "Xem văn bản sau khi tiền xử lý" để xem

### 5. Sắp xếp so sánh
Bảng so sánh ở giữa trang, dễ nhìn

---

## 📞 Cần giúp?

### Kiểm tra lại:
1. ✅ Python đã cài?
2. ✅ Dependencies đã cài?
3. ✅ Chạy từ thư mục d:\OPEN?
4. ✅ Trình duyệt mở http://localhost:8501?

### Chạy test:
```powershell
cd d:\OPEN
python test_system.py
```

Nếu tất cả test pass → Hệ thống OK ✅

---

## 🎉 Thành công!

Nếu bạn thấy:
- ✅ Ứng dụng Streamlit mở
- ✅ Text box để nhập
- ✅ Nút Phân tích
- ✅ Hiển thị kết quả

**→ Bạn đã triển khai thành công! 🎊**

---

## 📖 Tài liệu chi tiết

- `README.md` - Tài liệu đầy đủ
- `SUMMARY.md` - Tóm lược toàn hệ thống
- `API_DOCUMENTATION.py` - Cách dùng API
- `HUONG_DAN_TRIEN_KHAI.md` - Hướng dẫn chi tiết

---

**Happy Scam Detection! 🛡️**

**Liên hệ nếu có vấn đề.**
