import streamlit as st
import requests
import os
import pytesseract
from PIL import Image
from config import LANGUAGES, CATEGORIES
from database import save_wisdom
from components import display_success_message


HF_API_TOKEN = os.getenv("HF_API_TOKEN", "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") 
HF_HEADERS = {"Authorization": f"Bearer {HF_API_TOKEN}"}
LANGUAGE_DETECTION_API_URL = "https://api-inference.huggingface.co/models/papluca/xlm-roberta-base-language-detection"
SUMMARIZATION_API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"

def query_huggingface_api(api_url, payload):
    if not HF_API_TOKEN:
        st.error("Hugging Face API token is not set. Please set the HF_API_TOKEN environment variable.")
        return None
    try:
        response = requests.post(api_url, headers=HF_HEADERS, json=payload, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.warning(f"Could not connect to Hugging Face API. Error: {e}")
        return None

def detect_language(text):
    if not text.strip():
        return None
    payload = {"inputs": text}
    result = query_huggingface_api(LANGUAGE_DETECTION_API_URL, payload)
    if isinstance(result, list) and result and "label" in result[0]:
        return result[0]["label"]
    return None

def get_hf_summary(text):
    if not text.strip():
        return None
    payload = {"inputs": text, "parameters": {"min_length": 10, "max_length": 50}}
    result = query_huggingface_api(SUMMARIZATION_API_URL, payload)

    if isinstance(result, list) and result and "summary_text" in result:
        return result["summary_text"]
    return "Could not generate summary."

def render():
    st.header("📝 Share Your Wisdom")
    st.write("Found something inspiring? Upload a photo or type it directly.")


    uploaded_image = st.file_uploader(
        "📸 Upload a photo of wisdom/quote", 
        type=['png', 'jpg', 'jpeg'],
    )

    ocr_text = ""
    if uploaded_image:
        col1, col2 = st.columns(2)
        with col1:
            st.image(uploaded_image, caption="Uploaded Image", use_container_width=True)
        with col2:
            try:
                image = Image.open(uploaded_image)
                with st.spinner("Extracting text from image..."):
                    ocr_text = pytesseract.image_to_string(image)
                if ocr_text.strip():
                    st.info("✅ Text extracted successfully!")
                else:
                    st.warning("Could not extract any text from the image.")
            except Exception as e:
                st.error(f"OCR failed. Error: {e}")


    with st.form("wisdom_form", clear_on_submit=True):
        st.subheader("Enter the Wisdom Details")
        
        wisdom_text = st.text_area(
            "✍️ Wisdom/Quote Text*",
            height=150,
            placeholder="Type the wisdom here...",
            value=ocr_text.strip() if ocr_text else ""
        )

        detected_lang_code = detect_language(wisdom_text)
        if detected_lang_code:
            st.info(f"🌐 Language Detected by AI: **{detected_lang_code}**")

        col1, col2 = st.columns(2)
        with col1:

            language = st.selectbox("🗣️ Language*", LANGUAGES) 
        with col2:
            category = st.selectbox("🏷️ Category*", CATEGORIES)

        source = st.text_input("📍 Source", placeholder="e.g., Gita, a book, temple wall...")
        
        submitted = st.form_submit_button("🌟 Share This Wisdom", use_container_width=True, type="primary")

        if submitted:
            if wisdom_text.strip() and language and category:

                save_wisdom(uploaded_image, wisdom_text, language, source, category)
                display_success_message()
            else:
                st.error("⚠️ Please fill in all required (*) fields.")

    st.markdown("---")
    st.subheader("Optional AI Helper")


    wisdom_text_for_summary = st.text_area("Text to Summarize", value=wisdom_text, label_visibility="collapsed")
    
    if st.button("✨ Suggest Simplified Wisdom (Hugging Face AI)"):
        if wisdom_text_for_summary.strip():
            with st.spinner("Hugging Face AI is thinking..."):
                summary = get_hf_summary(wisdom_text_for_summary)
                if summary:
                    st.success("AI Suggestion:")
                    st.markdown(f"> {summary}")
        else:
            st.warning("Please enter some text above to get a summary.")

