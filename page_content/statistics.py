import streamlit as st
from database import get_all_wisdom
import plotly.express as px
import pandas as pd

def render():
    st.header("📊 Wisdom Collection Statistics")
    st.write("Insights into our growing wisdom repository")
    
    wisdom_entries = get_all_wisdom()
    
    if wisdom_entries:
        # Key metrics
        display_key_metrics(wisdom_entries)
        
        # Charts
        display_charts(wisdom_entries)
        
        # Recent activity
        display_recent_activity(wisdom_entries)
    else:
        st.info("📊 No data available yet. Start collecting wisdom to see amazing statistics!")

def display_key_metrics(entries):
    """Display key statistics"""
    total_wisdom = len(entries)
    languages = [entry[3] for entry in entries]
    categories = [entry[5] for entry in entries]
    
    unique_languages = list(set(languages))
    unique_categories = list(set(categories))
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("📚 Total Wisdom", total_wisdom, delta=f"+{total_wisdom}")
    with col2:
        st.metric("🗣️ Languages", len(unique_languages), delta="Growing")
    with col3:
        st.metric("🏷️ Categories", len(unique_categories), delta="Diverse")
    with col4:
        avg_per_day = total_wisdom / max(1, len(set([entry[6][:10] for entry in entries])))
        st.metric("📈 Daily Average", f"{avg_per_day:.1f}", delta="Trending")

def display_charts(entries):
    """Display statistical charts"""
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🗣️ Language Distribution")
        lang_data = {}
        for entry in entries:
            lang = entry[3]
            lang_data[lang] = lang_data.get(lang, 0) + 1
        
        if lang_data:
            df_lang = pd.DataFrame(list(lang_data.items()), columns=['Language', 'Count'])
            fig_lang = px.pie(df_lang, values='Count', names='Language', 
                             title="Wisdom by Language")
            st.plotly_chart(fig_lang, use_container_width=True)
    
    with col2:
        st.subheader("🏷️ Category Breakdown")
        cat_data = {}
        for entry in entries:
            cat = entry[5]
            cat_data[cat] = cat_data.get(cat, 0) + 1
        
        if cat_data:
            df_cat = pd.DataFrame(list(cat_data.items()), columns=['Category', 'Count'])
            fig_cat = px.bar(df_cat, x='Category', y='Count', 
                           title="Wisdom by Category")
            st.plotly_chart(fig_cat, use_container_width=True)

def display_recent_activity(entries):
    """Display recent wisdom entries"""
    st.markdown("---")
    st.subheader("📅 Recent Activity")
    
    recent_entries = entries[:5]
    
    for entry in recent_entries:
        st.markdown(f'''
        <div class="wisdom-card">
            <strong>📝 "{entry[2][:80]}{'...' if len(entry[2]) > 80 else ''}"</strong><br>
            <small>🗣️ {entry[3]} • 🏷️ {entry[5]} • 📅 {entry[6][:10]}</small>
        </div>
        ''', unsafe_allow_html=True)
