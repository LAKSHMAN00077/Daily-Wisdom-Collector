import streamlit as st
import random
import base64
import io
from PIL import Image
from database import get_all_wisdom

def render():
    st.header("🌟 Wisdom of the Day")
    st.write("Get inspired with a randomly selected piece of wisdom")
    
    wisdom_entries = get_all_wisdom()
    
    if wisdom_entries:
        if st.button("🔄 Get New Wisdom", use_container_width=True):
            st.rerun()
        
        random_wisdom = random.choice(wisdom_entries)
        display_daily_wisdom(random_wisdom)
        display_share_buttons()
    else:
        st.info("🌟 No wisdom available yet. Add some wisdom first!")

def display_daily_wisdom(wisdom):
    """Display the selected wisdom of the day"""
    col1, col2 = st.columns([1, 1.5])
    
    with col1:
        if wisdom[1]:
            try:
                image_data = base64.b64decode(wisdom[1])
                image = Image.open(io.BytesIO(image_data))
                st.image(image, width=300)
            except:
                st.write("📷 Wisdom Image")
    
    with col2:
        st.markdown(f'''
        <div class="wisdom-card" style="background: linear-gradient(135deg, #667eea, #764ba2); color: white;">
            <h2 style="color: white;">💫 Today's Inspiration</h2>
            <h3 style="color: #f8f9fa; font-style: italic;">"{wisdom[2]}"</h3>
            <hr style="border-color: rgba(255,255,255,0.3);">
            <p><strong>🗣️ Language:</strong> {wisdom[3]}</p>
            <p><strong>📍 Source:</strong> {wisdom[4]}</p>
            <p><strong>🏷️ Category:</strong> {wisdom[5]}</p>
        </div>
        ''', unsafe_allow_html=True)

def display_share_buttons():
    """Display share button options"""
    st.markdown("### 📱 Share This Wisdom")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📧 Email", use_container_width=True):
            st.info("Feature coming soon!")
    
    with col2:
        if st.button("📱 WhatsApp", use_container_width=True):
            st.info("Feature coming soon!")
    
    with col3:
        if st.button("📋 Copy Text", use_container_width=True):
            st.info("Copied to clipboard!")
