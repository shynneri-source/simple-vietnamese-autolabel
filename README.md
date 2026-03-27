# Lab NLP: Auto Label - Phân Tích Cảm Xúc & Phát Hiện Spam

| Họ tên | Mã sinh viên |
|--------|--------------|
| Phước | 123000218 |

---

## 📖 Giới thiệu

Ứng dụng **Auto Label** sử dụng xử lý ngôn ngữ tự nhiên (NLP) để tự động phân tích bình luận Facebook tiếng Việt với các chức năng:

- **Phân tách từ** (Word Segmentation) - Tách câu thành các từ có nghĩa
- **Phân tích cảm xúc** (Sentiment Analysis) - Xác định cảm xúc: Tích cực / Tiêu cực / Trung lập
- **Phát hiện spam** (Spam Detection) - Nhận diện bình luận spam dựa trên nhiều đặc điểm

---

## 🚀 Cài đặt

### Yêu cầu hệ thống

- Python >= 3.10
- uv (Python package manager)

### Cài đặt dependencies

```bash
uv sync
```

### Chạy ứng dụng

```bash
uv run streamlit run app.py
```

Truy cập: **http://localhost:8501**

---

## 📝 Hướng dẫn sử dụng

1. **Upload file CSV** với định dạng:
   - Cột bắt buộc: `id`, `text`
   - Mã hóa: UTF-8

2. **Xem kết quả phân tích**:
   - Dashboard thống kê
   - Biểu đồ phân bố cảm xúc và spam
   - Bảng kết quả chi tiết

3. **Lọc dữ liệu** (tuỳ chọn):
   - Lọc theo cảm xúc
   - Lọc theo trạng thái spam

4. **Xuất kết quả**:
   - Nút "Tải CSV" để xuất file kết quả

---

## 🛠️ Công nghệ sử dụng

| Thành phần | Phiên bản | Mô tả |
|------------|-----------|-------|
| **Python** | >= 3.10 | Ngôn ngữ lập trình |
| **Streamlit** | >= 1.55.0 | Framework giao diện web |
| **underthesea** | >= 9.2.0 | Thư viện NLP tiếng Việt |
| **pandas** | >= 2.3.0 | Xử lý dữ liệu |

---

## 📁 Cấu trúc file

```
auto_label/
├── app.py                          # File chính chạy ứng dụng
├── app_auto_label_todo.py          # File bài tập (TODO version)
├── pyproject.toml                  # Quản lý dependencies
├── README.md                       # File hướng dẫn này
├── .streamlit/
│   └── config.toml                 # Cấu hình Streamlit
├── models/
│   └── train_vi_sentiment.py       # Script training model
└── facebook_comments_*.csv         # Dữ liệu mẫu
```

---

## 🔍 Chi tiết kỹ thuật

### Phân tách từ (Word Tokenization)

Sử dụng hàm `word_tokenize` từ thư viện `underthesea`:

```python
from underthesea import word_tokenize

text = "Chào bạn, hôm nay trời đẹp quá"
tokens = word_tokenize(text, format="text")
# Output: "Chào bạn , hôm_nay trời đẹp quá"
```

### Phân tích cảm xúc (Sentiment Analysis)

Sử dụng hàm `sentiment` từ thư viện `underthesea`:

```python
from underthesea import sentiment

text = "Sản phẩm rất tốt, mình rất thích"
label = sentiment(text)
# Output: "positive"
```

### Phát hiện Spam

Thuật toán phát hiện spam dựa trên:

| Đặc điểm | Mô tả |
|----------|-------|
| **Link/URL** | Chứa http, www, .com, .vn, bit.ly, tinyurl |
| **Số điện thoại** | Chuỗi 10-11 chữ số |
| **Từ khóa spam** | inbox, liên hệ, giá rẻ, miễn phí, zalo... |
| **Lặp ký tự** | Ký tự lặp >= 6 lần (aaaaaa, !!!!!!) |

---

## 📊 Kết quả mẫu

| id | text | tokenized | sentiment | spam |
|----|------|-----------|-----------|------|
| 1 | Dịch vụ rất tốt | Dịch_vụ rất tốt | positive | không spam |
| 2 | Inbox mình nhận voucher | Inbox mình nhận voucher | neutral | spam |

---

## 🎨 Giao diện

Ứng dụng hỗ trợ cả **Dark Theme** và **Light Theme**, tự động chuyển đổi theo cài đặt hệ thống.

### Tính năng giao diện:

- 📊 Dashboard với metrics và biểu đồ
- 🔍 Bộ lọc dữ liệu theo cảm xúc và spam
- 💾 Xuất file CSV với UTF-8 BOM (tương thích Excel)
- 📱 Responsive design

---

## 📚 Tài liệu tham khảo

- [underthesea Documentation](https://underthesea.readthedocs.io/)
- [underthesea GitHub](https://github.com/undertheseanlp/underthesea)
- [Streamlit Documentation](https://docs.streamlit.io/)

---

## 📄 License

Dự án phục vụ mục đích học tập - Lab NLP.

---

## 📧 Liên hệ

Mọi thắc mắc vui lòng liên hệ giảng viên hướng dẫn hoặc trợ giảng.
