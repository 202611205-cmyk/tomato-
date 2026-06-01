import streamlit as st

st.set_page_config(page_title="스마트팜 착과율 예측 시스템", layout="centered")

st.markdown("""
<style>
    .main > div { padding-top: 2rem; }
    .info-box {
        background-color: #f0fff4;
        border: 1px solid #9ae6b4;
        border-radius: 10px;
        padding: 18px 22px;
        font-size: 1rem;
        font-weight: 500;
        color: #276749;
        margin-bottom: 1.5rem;
    }
    .result-box {
        background-color: #f0fff4;
        border: 1px solid #9ae6b4;
        border-radius: 10px;
        padding: 2rem;
        text-align: center;
        margin-top: 1rem;
    }
    .result-title {
        font-size: 1.3rem;
        font-weight: 700;
        color: #276749;
        margin-bottom: 1rem;
    }
    .result-value {
        font-size: 3rem;
        font-weight: 800;
        color: #276749;
    }
    .result-caption {
        color: #4a5568;
        margin-top: 0.5rem;
        font-size: 0.95rem;
    }
    .section-title {
        font-size: 1.2rem;
        font-weight: 700;
        margin-bottom: 1rem;
        color: #1a202c;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center;'>🍅 스마트팜 착과율 예측 시스템</h1>", unsafe_allow_html=True)

st.markdown('<div class="info-box">📌 환경 데이터를 입력하면 AI가 착과율을 예측합니다.</div>', unsafe_allow_html=True)

st.markdown('<div class="section-title">🌿 환경 데이터 입력</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.caption("내부온도 (°C)")
    temp = st.number_input("내부온도", min_value=0.0, max_value=50.0, value=25.0, step=0.5, label_visibility="collapsed")
with col2:
    st.caption("내부습도 (%)")
    humidity = st.number_input("내부습도", min_value=0.0, max_value=100.0, value=70.0, step=0.5, label_visibility="collapsed")
with col3:
    st.caption("지온 (°C)")
    soil_temp = st.number_input("지온", min_value=0.0, max_value=50.0, value=22.0, step=0.5, label_visibility="collapsed")

st.markdown("<br>", unsafe_allow_html=True)

if st.button("🔍 착과율 예측하기", use_container_width=True):
    predicted = max(0.0, min(100.0,
        (temp * 0.4) + (humidity * 0.1) + (soil_temp * 0.3) - 20
    ))
    st.markdown(f"""
    <div class="result-box">
        <div class="result-title">📈 예측 결과</div>
        <div class="result-value">{predicted:.1f}%</div>
        <div class="result-caption">예상 착과율입니다.</div>
    </div>
    """, unsafe_allow_html=True)
