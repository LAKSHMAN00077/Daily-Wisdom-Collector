import streamlit as st
import base64
import io
from PIL import Image
from datetime import datetime
from pathlib import Path

def render_header():
    st.markdown('''
    <div class="main-header">
        <h1>🌟 Daily Wisdom Collector 🌟</h1>
        <p>Preserving India's Cultural Wisdom, One Quote at a Time</p>
    </div>
    ''', unsafe_allow_html=True)

def render_sidebar():
    """Clean sidebar navigation"""
    st.sidebar.markdown("### 📚 Navigation")
    st.sidebar.markdown("---")


    
    # Clean navigation - no dropdown, just selection
    page_options = [
        "📝 Submit Wisdom",
        "📖 Browse Collection", 
        "📊 Statistics",
        "🌟 Wisdom of the Day"
    ]
    
    page = st.sidebar.selectbox(
        "Choose a page:",
        page_options,
        label_visibility="collapsed"
    )
    
    # Add quick stats in sidebar
    add_sidebar_stats()
    
    return page

def add_sidebar_stats():
    """Add statistics to sidebar"""
    from database import get_all_wisdom
    
    wisdom_entries = get_all_wisdom()
    
    if wisdom_entries:
        st.sidebar.markdown("---")
        st.sidebar.markdown("### 📈 Quick Stats")
        
        total = len(wisdom_entries)
        languages = len(set([entry[3] for entry in wisdom_entries]))
        categories = len(set([entry[5] for entry in wisdom_entries]))
        
        st.sidebar.metric("📚 Total Wisdom", total)
        st.sidebar.metric("🗣️ Languages", languages)
        st.sidebar.metric("🏷️ Categories", categories)

def display_wisdom_card(entry):
    """Enhanced wisdom card display"""
    col1, col2 = st.columns([1, 2])
    
    with col1:
        if entry[1]:  # If image exists
            try:
                image_data = base64.b64decode(entry[1])
                image = Image.open(io.BytesIO(image_data))
                st.image(image, width=250, caption="Wisdom Image")
            except:
                st.markdown("""
                <div style="
                    width: 250px; 
                    height: 200px; 
                    background: linear-gradient(45deg, #f0f0f0, #e0e0e0);
                    border-radius: 10px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    color: #666;
                    font-size: 48px;
                ">📷</div>
                """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f'''
        <div class="wisdom-card">
            <h4 style="color: #667eea; margin-bottom: 1rem;">
                📝 "{entry[2][:100]}{'...' if len(entry[2]) > 100 else ''}"
            </h4>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 0.5rem;">
                <p><strong>🗣️ Language:</strong> {entry[3]}</p>
                <p><strong>📍 Source:</strong> {entry[4]}</p>
                <p><strong>🏷️ Category:</strong> {entry[5]}</p>
                <p><strong>📅 Date:</strong> {entry[6][:10]}</p>
            </div>
            <div style="margin-top: 1rem;">
                <span style="background: #667eea; color: white; padding: 0.2rem 0.5rem; border-radius: 10px; font-size: 0.8rem; margin-right: 0.5rem;">
                    {entry[3]}
                </span>
                <span style="background: #764ba2; color: white; padding: 0.2rem 0.5rem; border-radius: 10px; font-size: 0.8rem;">
                    {entry[5].split('/')[0]}
                </span>
            </div>
        </div>
        ''', unsafe_allow_html=True)

def display_success_message():
    """Enhanced success message"""
    st.markdown('''
    <div class="success-message">
        <h3>🎉 Thank You!</h3>
        <p>Your wisdom has been added and will inspire thousands!</p>
        <p style="font-size: 0.9em; opacity: 0.8;">✨ Contributing to India's digital heritage</p>
    </div>
    ''', unsafe_allow_html=True)
    st.balloons()

def render_top_stats():
    """Display top statistics bar"""
    from database import get_all_wisdom
    
    wisdom_entries = get_all_wisdom()
    
    if wisdom_entries:
        col1, col2, col3, col4 = st.columns(4)
        
        total = len(wisdom_entries)
        languages = len(set([entry[3] for entry in wisdom_entries]))
        categories = len(set([entry[5] for entry in wisdom_entries]))
        
        # Fixed the datetime usage - now it will work!
        today_count = len([e for e in wisdom_entries if e[6][:10] == str(datetime.now())[:10]])
        
        with col1:
            st.metric("📚 Total Wisdom", total, delta=f"+{total}")
        with col2:
            st.metric("🗣️ Languages", languages, delta="Growing")
        with col3:
            st.metric("🏷️ Categories", categories, delta="Diverse")
        with col4:
            st.metric("📅 Today", today_count, delta=f"+{today_count}")
        
        st.markdown("---")
