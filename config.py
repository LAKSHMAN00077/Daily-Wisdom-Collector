import streamlit as st

def setup_page_config():
    st.set_page_config(
        page_title="Daily Wisdom Collector 🌟",
        page_icon="🌟",
        layout="wide",
        initial_sidebar_state="expanded"
    )

# App constants
LANGUAGES = [
    "Hindi", "English", "Tamil", "Telugu", "Bengali",
    "Gujarati", "Marathi", "Punjabi", "Kannada", "Malayalam",
    "Sanskrit", "Urdu", "Other"
]

CATEGORIES = [
    "Religious/Spiritual", "Motivational", "Traditional Proverb",
    "Life Advice", "Philosophical", "Educational", "Cultural"
]
