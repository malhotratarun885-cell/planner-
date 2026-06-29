import streamlit as st
import pandas as pd
import time

# 1. डेटाबेस
syllabus_data = {
    "Topic": ["Number System", "Profit & Loss", "Geometry", "Algebra", "Tenses", "Vocabulary", "Syllogism", "Series", "संधि", "समास", "मुहावरे", "हरियाणा का इतिहास", "हरियाणा की भूगोल", "हरियाणा की योजनाएं"],
    "Category": ["CGL", "CGL", "CGL", "CGL", "CGL", "CGL", "CGL", "CGL", "Hindi", "Hindi", "Hindi", "Haryana GK", "Haryana GK", "Haryana GK"],
    "Weightage": [5, 5, 4, 5, 3, 5, 4, 4, 3, 3, 5, 5, 4, 5]
}
df = pd.DataFrame(syllabus_data)

st.set_page_config(page_title="AI Planner Pro", layout="centered")
st.title("🎯 CGL & CET AI Planner Pro")

# 2. सिलेक्शन
cat = st.selectbox("📂 कैटेगरी चुनें:", df["Category"].unique())
topic = st.selectbox("📖 टॉपिक चुनें:", df[df["Category"] == cat]["Topic"].unique())
strength = st.slider("💪 आपकी स्ट्रेंथ (1=कमजोर, 5=मास्टर):", 1, 5, 3)

# 3. टाइमर लॉजिक
st.markdown("---")
st.subheader("⏱️ Live Study Timer")

if "timer_running" not in st.session_state:
    st.session_state.timer_running = False

col1, col2 = st.columns(2)
with col1:
    if st.button("▶️ स्टार्ट पढ़ाई"):
        st.session_state.timer_running = True
with col2:
    if st.button("⏹️ स्टॉप / सेव"):
        st.session_state.timer_running = False

if st.session_state.timer_running:
    st.warning("🔥 पढ़ाई चल रही है... ध्यान भटकने न दें!")
    # यहाँ हम रीयल-टाइम में टाइमर दिखा सकते हैं
else:
    st.success("✅ टाइमर बंद है। मेहनत को ट्रैक करें!")

# 4. AI सुझाव
if st.button("🚀 AI प्लान और टाइम देखें"):
    hours = round((df[df["Topic"] == topic]["Weightage"].iloc[0] * 4) * {1: 2.0, 2: 1.5, 3: 1.0, 4: 0.6, 5: 0.3}[strength], 1)
    st.info(f"💡 आपको '{topic}' के लिए **{hours} घंटे** देने चाहिए।")
