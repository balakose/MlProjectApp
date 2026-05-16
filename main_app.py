import streamlit as st

# Page configuration
st.set_page_config(
    page_title="AI Model Hub",
    page_icon="🚀",
    layout="wide"
)

# Define all the pages
dashboard = st.Page("dashboard.py", title="Dashboard", icon="🏠", default=True)
suv = st.Page("pages/suv_car/suv_predictor.py", title="SUV Predictor", icon="🚗")
survival = st.Page("pages/patient/patient_survival.py", title="Patient Survival", icon="🏥")
emotion = st.Page("pages/emotions/emotion_analyzer.py", title="Emotion AI", icon="🎭")
recom = st.Page("pages/electronics_recommendation/app.py", title="Electronics Recommender", icon="💻")
career = st.Page("pages/education_recommendation/career_discovery.py", title="Career Discovery", icon="🎓")

# Setup Navigation Menu
pages = {
    "Home": [dashboard],
    "AI Models": [suv, survival, emotion, recom, career]
}

pg = st.navigation(pages)

# Sidebar styling
with st.sidebar:
    st.info("Choose a model from the list above to begin testing.")
    st.success("Developer: Bala")

# Run the selected page
pg.run()