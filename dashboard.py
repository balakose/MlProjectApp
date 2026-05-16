import streamlit as st

st.title("🌟 AI Projects Innovation Dashboard")
st.markdown("---")

st.subheader("Select a Project to Launch:")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 🚗 SUV Predictor")
    st.write("Predicts customer purchasing behavior.")
    if st.button("Open SUV Model", key="suv"):
        st.switch_page("pages/suv_car/suv_predictor.py")

with col2:
    st.markdown("### 🏥 Patient Survival")
    st.write("Clinical analysis of patient records.")
    if st.button("Open Survival Model", key="survival"):
        st.switch_page("pages/patient/patient_survival.py")

with col3:
    st.markdown("### 🎭 Emotion AI")
    st.write("Real-time sentiment and emotion analysis.")
    if st.button("Open Emotion AI", key="emotion"):
        st.switch_page("pages/emotions/emotion_analyzer.py")

st.markdown("---")

col4, col5 = st.columns(2)

with col4:
    st.markdown("### 💻 Electronics Recommender")
    st.write("Product suggestions based on similarity.")
    if st.button("Open Recommender", key="recom"):
        st.switch_page("pages/electronics_recommendation/app.py")

with col5:
    st.markdown("### 🎓 Career Discovery")
    st.write("Predicting the best career path for students.")
    if st.button("Open Career Model", key="career"):
        st.switch_page("pages/education_recommendation/career_discovery.py")

st.divider()
st.caption("Developed by Bala | CSE Student | GitHub: @BalaAIHub")
