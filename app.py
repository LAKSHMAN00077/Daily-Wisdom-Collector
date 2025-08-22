import streamlit as st
from config import setup_page_config
from styles import load_css
from database import init_db
from page_content import submit_wisdom, browse_wisdom, statistics, wisdom_of_the_day
from components import render_header, render_sidebar

def main():
    # Setup
    setup_page_config()
    init_db()
    load_css()
    
    # Render components
    render_header()
    page = render_sidebar()
    
    # Route to pages
    if page == "📝 Submit Wisdom":
        submit_wisdom.render()
    elif page == "📖 Browse Collection":
        browse_wisdom.render()
    elif page == "📊 Statistics":
        statistics.render()
    elif page == "🌟 Wisdom of the Day":
        wisdom_of_the_day.render()

if __name__ == "__main__":
    main()
