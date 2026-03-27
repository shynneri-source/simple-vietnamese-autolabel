
import re
import streamlit as st
import pandas as pd
from underthesea import word_tokenize, sentiment


# ============================================================================
# CẤU HÌNH TRANG
# ============================================================================
st.set_page_config(
    page_title="Lab NLP - Auto Label",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# CUSTOM CSS STYLING
# ============================================================================
st.markdown("""
<style>
    /* Main container styling */
    .main > div {padding-top: 2rem;}
    
    /* Metric cards */
    .metric-card {
        background: linear-gradient(135deg, var(--card-bg), var(--card-bg-secondary));
        padding: 1.5rem;
        border-radius: 1rem;
        border: 1px solid var(--border-color);
        margin-bottom: 1rem;
    }
    
    /* Status badges */
    .badge-positive {
        background-color: #22c55e;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-weight: 600;
    }
    .badge-negative {
        background-color: #ef4444;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-weight: 600;
    }
    .badge-neutral {
        background-color: #6b7280;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-weight: 600;
    }
    .badge-spam {
        background-color: #f97316;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-weight: 600;
    }
    
    /* Dataframe styling */
    div[data-testid="stDataFrame"] {
        border-radius: 0.75rem;
        overflow: hidden;
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background: var(--sidebar-bg);
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# HÀM TIỆN ÍCH
# ============================================================================
def detect_spam(text: str) -> bool:
    """
    Phát hiện comment spam dựa trên các đặc điểm phổ biến.
    Trả về True nếu là spam, False nếu không.
    """
    t = text.lower()

    # Check for links
    if re.search(r"https?://|www\.|\.com|\.vn|\.net|bit\.ly|tinyurl\.com", t):
        return True

    # Check for phone numbers
    if re.search(r"(\d[\d\.\-]{8,}\d)", t):
        return True

    # Check for spam keywords
    spam_keywords = [
        "liên hệ", "inbox", "dm", "giá rẻ", "miễn phí", "zalo",
        "khuyến mãi", "giveaway", "voucher", "giảm giá", "uy tín",
        "kiếm tiền", "triệu", "click", "đăng ký", "nhận ngay"
    ]
    if any(kw in t for kw in spam_keywords):
        return True

    # Check for repeated characters
    if re.search(r"(.)\1{5,}", t):
        return True

    return False


def get_sentiment_icon(label: str) -> str:
    """Return emoji icon for sentiment label."""
    icons = {
        "positive": "😊",
        "negative": "😢",
        "neutral": "😐"
    }
    return icons.get(label, "❓")


def get_sentiment_color(label: str) -> str:
    """Return color class for sentiment label."""
    colors = {
        "positive": "badge-positive",
        "negative": "badge-negative",
        "neutral": "badge-neutral"
    }
    return colors.get(label, "")


# ============================================================================
# SIDEBAR
# ============================================================================
with st.sidebar:
    st.markdown("### 🎛️ Tuỳ chọn")
    
    st.markdown("---")
    st.markdown("### 📊 Thông tin")
    
    st.info("""
    **Chức năng:**
    - Phân tách từ tiếng Việt
    - Phân tích cảm xúc
    - Phát hiện spam
    
    **Thư viện:** underthesea v9+
    
    **Định dạng file:** CSV với cột `id`, `text`
    """)
    
    st.markdown("---")
    st.caption("Developed with ❤️ for NLP Lab")


# ============================================================================
# MAIN CONTENT
# ============================================================================
st.markdown("""
<div style="text-align: center; margin-bottom: 2rem;">
    <h1 style="font-size: 2.5rem; margin-bottom: 0.5rem;">
        🤖 Lab NLP: Auto Label
    </h1>
    <p style="color: var(--text-color); opacity: 0.8;">
        Tự động gán nhãn & phân tách từ cho bình luận Facebook tiếng Việt
    </p>
</div>
""", unsafe_allow_html=True)

# File uploader
uploaded_file = st.file_uploader(
    "📁 Upload file CSV",
    type=["csv"],
    help="File CSV cần có cột 'id' và 'text'"
)

if uploaded_file is None:
    st.markdown("""
    <div style="text-align: center; padding: 3rem; border: 2px dashed var(--border-color); border-radius: 1rem; margin: 2rem 0;">
        <div style="font-size: 3rem; margin-bottom: 1rem;">📤</div>
        <h3>Chưa có file nào được upload</h3>
        <p style="opacity: 0.7;">Vui lòng upload file CSV để bắt đầu phân tích</p>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# Read and validate CSV
df = pd.read_csv(uploaded_file)

if not {"id", "text"}.issubset(df.columns):
    st.error("❌ File CSV cần có ít nhất 2 cột: **id** và **text**")
    st.stop()

st.success(f"✅ Đã load **{len(df):,}** dòng. Đang xử lý...")

# Progress bar
progress_bar = st.progress(0)
status_text = st.empty()

# Process data
tokenized_list = []
sentiment_list = []

for i, row in df.iterrows():
    text = str(row["text"])
    
    # Word tokenization
    tokens = word_tokenize(text, format="text")
    tokenized_list.append(tokens)
    
    # Sentiment analysis
    label = sentiment(text)
    sentiment_list.append(label)
    
    # Update progress
    progress = (i + 1) / len(df)
    progress_bar.progress(progress)
    status_text.text(f"Đang xử lý: {i + 1:,} / {len(df):,} dòng ({progress:.1%})")

progress_bar.empty()
status_text.empty()

# Add results to dataframe
df["tokenized"] = tokenized_list
df["sentiment_label"] = sentiment_list
df["spam"] = df["text"].apply(lambda x: detect_spam(str(x)))
df["spam_label"] = df["spam"].map({True: "spam", False: "không spam"})
df["spam_label_vn"] = df["spam"].map({True: "Spam", False: "Không spam"})

sentiment_vn_map = {"positive": "Tích cực", "negative": "Tiêu cực", "neutral": "Trung lập"}
df["sentiment_label_vn"] = df["sentiment_label"].map(sentiment_vn_map).fillna(df["sentiment_label"])

st.success("✨ Hoàn tất xử lý!")

# ============================================================================
# DASHBOARD
# ============================================================================
st.markdown("### 📊 Dashboard thống kê")

# Calculate statistics
sentiment_counts = df["sentiment_label_vn"].value_counts()
spam_counts = df["spam_label_vn"].value_counts()

# Create metrics row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Tổng số dòng",
        value=f"{len(df):,}",
        delta=None
    )

with col2:
    positive_count = sentiment_counts.get("Tích cực", 0)
    st.metric(
        label="😊 Tích cực",
        value=f"{positive_count:,}",
        delta=f"{(positive_count/len(df)*100):.1f}%" if len(df) > 0 else None
    )

with col3:
    negative_count = sentiment_counts.get("Tiêu cực", 0)
    st.metric(
        label="😢 Tiêu cực",
        value=f"{negative_count:,}",
        delta=f"{(negative_count/len(df)*100):.1f}%" if len(df) > 0 else None
    )

with col4:
    spam_count = spam_counts.get("Spam", 0)
    st.metric(
        label="🚫 Spam",
        value=f"{spam_count:,}",
        delta=f"{(spam_count/len(df)*100):.1f}%" if len(df) > 0 else None,
        delta_color="inverse"
    )

st.markdown("---")

# Charts
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.markdown("#### 🎭 Phân bố cảm xúc")
    sentiment_chart_df = sentiment_counts.reset_index()
    sentiment_chart_df.columns = ["sentiment", "count"]
    st.bar_chart(
        sentiment_chart_df.set_index("sentiment"),
        width="stretch",
        height=300
    )

with chart_col2:
    st.markdown("#### 🛡️ Phân bố spam")
    spam_chart_df = spam_counts.reset_index()
    spam_chart_df.columns = ["spam_status", "count"]
    st.bar_chart(
        spam_chart_df.set_index("spam_status"),
        width="stretch",
        height=300
    )

# ============================================================================
# DETAILED RESULTS
# ============================================================================
st.markdown("---")
st.markdown("### 📋 Kết quả chi tiết")

# Filter options
with st.expander("🔍 Bộ lọc", expanded=False):
    filter_col1, filter_col2, filter_col3 = st.columns(3)
    
    with filter_col1:
        sentiment_filter = st.multiselect(
            "Cảm xúc",
            options=df["sentiment_label_vn"].unique().tolist(),
            default=df["sentiment_label_vn"].unique().tolist()
        )
    
    with filter_col2:
        spam_filter = st.multiselect(
            "Trạng thái spam",
            options=df["spam_label_vn"].unique().tolist(),
            default=df["spam_label_vn"].unique().tolist()
        )
    
    with filter_col3:
        st.markdown("")
        clear_filters = st.button("Xóa bộ lọc")
        if clear_filters:
            st.rerun()

# Apply filters
filtered_df = df[
    df["sentiment_label_vn"].isin(sentiment_filter) &
    df["spam_label_vn"].isin(spam_filter)
]

st.markdown(f"Hiển thị **{len(filtered_df):,}** / **{len(df):,}** dòng")

# Display dataframe
display_cols = [
    "id", "text", "tokenized", 
    "spam_label_vn", "sentiment_label_vn"
]

st.dataframe(
    filtered_df[display_cols],
    width="stretch",
    height=500,
    column_config={
        "id": st.column_config.NumberColumn("ID", width=80),
        "text": st.column_config.TextColumn("Nội dung", width=400),
        "tokenized": st.column_config.TextColumn("Phân tách từ", width=300),
        "spam_label_vn": st.column_config.TextColumn("Spam", width=100),
        "sentiment_label_vn": st.column_config.TextColumn("Cảm xúc", width=100),
    }
)

# ============================================================================
# EXPORT
# ============================================================================
st.markdown("---")
st.markdown("### 💾 Xuất dữ liệu")

export_col1, export_col2 = st.columns([1, 3])

with export_col1:
    csv_data = df[display_cols].to_csv(index=False, encoding="utf-8-sig")
    st.download_button(
        label="⬇️ Tải CSV",
        data=csv_data,
        file_name="nlp_auto_labels_output.csv",
        mime="text/csv",
        use_container_width=True
    )

with export_col2:
    st.markdown("""
    **Ghi chú:**
    - File CSV xuất ra bao gồm tất cả các dòng đã xử lý
    - Mã hóa: UTF-8 với BOM (tương thích Excel)
    - Các cột: id, text, tokenized, spam_label_vn, sentiment_label_vn
    """)
