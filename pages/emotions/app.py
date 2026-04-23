import streamlit as st
from transformers import pipeline
import pandas as pd

# Page Configuration
st.set_page_config(page_title="Emotion Analyzer", page_icon="😊")

st.title("🎭 Real-time Emotion Detection")
st.markdown("Enter a sentence below to see the underlying emotions.")

# Load Model (Cached to save memory and time)
@st.cache_resource
def load_classifier():
    return pipeline(
        "text-classification", 
        model="bhadresh-savani/bert-base-uncased-emotion", 
        top_k=None
    )

classifier = load_classifier()

# User Interaction
user_input = st.text_input("How are you feeling?", "I am working on my new AI project!")

if st.button("Analyze"):
    if user_input.strip() != "":
        prediction = classifier(user_input)
        
        # Formatting results
        data = pd.DataFrame(prediction[0])
        
        # Display Results
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("### Emotion Scores")
            st.dataframe(data.style.highlight_max(axis=0))
            
        with col2:
            st.write("### Visualization")
            st.bar_chart(data.set_index('label'))
    else:
        st.error("Please enter some text first!")