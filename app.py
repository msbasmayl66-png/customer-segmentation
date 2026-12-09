import streamlit as st
import joblib
import pandas as pd

st.set_page_config(page_title="تقسيم العملاء", page_icon="📊")

kmeans = joblib.load("kmeans_model.pkl")
scaler = joblib.load("scaler.pkl")

segment_names = {
    0: ("عملاء دخل وإنفاق متوسطان (متوسط أعمارهم أكبر)", "عروض ولاء وخصومات موسمية"),
    1: ("عملاء دخل وإنفاق مرتفعان (VIP)", "برامج VIP ومنتجات فاخرة"),
    2: ("عملاء دخل محدود وإنفاق جيد", "عروض تقسيط وخصومات"),
    3: ("عملاء دخل مرتفع وإنفاق منخفض", "حملات مخصصة لتحفيزهم على الشراء"),
}

def age_group(a):
    if a < 18:
        return "أطفال"
    if a <= 35:
        return "شباب"
    if a <= 55:
        return "منتصف العمر"
    return "كبار سن"

st.markdown("<h1 style='text-align:right; direction:rtl'>📊 تقسيم العملاء</h1>",
            unsafe_allow_html=True)

age = st.number_input("العمر (18-70)", min_value=18, max_value=70, value=30, step=1)
income = st.number_input("الدخل السنوي بالألف دولار (15-137)", min_value=15, max_value=137, value=60, step=1)
spending = st.number_input("درجة الإنفاق (1-100)", min_value=1, max_value=100, value=50, step=1)

if st.button("حدد شريحة العميل"):
    df = pd.DataFrame([[age, income, spending]], columns=scaler.feature_names_in_)
    c = int(kmeans.predict(scaler.transform(df))[0])
    name, tip = segment_names[c]
    st.markdown(f"""
    <div style='direction:rtl; text-align:right; font-size:18px;
                line-height:2; padding:15px; border:1px solid #888;
                border-radius:10px;'>
        <b>الفئة العمرية:</b> {age_group(age)}<br>
        <b>الشريحة:</b> {name}<br>
        <b>التوصية التسويقية:</b> {tip}
    </div>""", unsafe_allow_html=True)
