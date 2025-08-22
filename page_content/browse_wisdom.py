import streamlit as st
from database import get_all_wisdom
from components import display_wisdom_card, render_top_stats

def render():
    # Show top stats
    render_top_stats()
    
    st.header("📖 Browse Wisdom Collection")
    st.write("Explore the growing repository of Indian wisdom")
    
    wisdom_entries = get_all_wisdom()
    
    if wisdom_entries:
        # Enhanced filter section
        with st.expander("🔍 Filter & Search Options", expanded=True):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                languages = sorted(list(set([entry[3] for entry in wisdom_entries])))
                selected_language = st.selectbox("🗣️ Language:", ["All"] + languages)
            
            with col2:
                categories = sorted(list(set([entry[5] for entry in wisdom_entries])))
                selected_category = st.selectbox("🏷️ Category:", ["All"] + categories)
            
            with col3:
                search_term = st.text_input("🔍 Search:", placeholder="Keywords, source...")
        
        # Apply filters
        filtered_entries = apply_filters(wisdom_entries, selected_language, selected_category, search_term)
        
        # Results summary
        col1, col2 = st.columns([3, 1])
        with col1:
            st.write(f"**Found {len(filtered_entries)} of {len(wisdom_entries)} wisdom entries**")
        with col2:
            if st.button("🔄 Refresh", use_container_width=True):
                st.rerun()
        
        st.markdown("---")
        
        # Display entries
        if filtered_entries:
            for i, entry in enumerate(filtered_entries):
                display_wisdom_card(entry)
                if i < len(filtered_entries) - 1:
                    st.markdown("---")
        else:
            st.info("No wisdom matches your filters. Try adjusting your search criteria.")
    
    else:
        st.info("📖 No wisdom entries yet. Be the first to share some inspiring wisdom! 🌟")
        if st.button("➕ Add First Wisdom", use_container_width=True, type="primary"):
            st.switch_page("pages/submit_wisdom.py")

def apply_filters(entries, language, category, search_term):
    """Apply filters to wisdom entries"""
    filtered = entries
    
    if language != "All":
        filtered = [e for e in filtered if e[3] == language]
    
    if category != "All":
        filtered = [e for e in filtered if e[5] == category]
    
    if search_term:
        filtered = [e for e in filtered 
                   if search_term.lower() in e[2].lower() or 
                      search_term.lower() in e[4].lower() or
                      search_term.lower() in e[3].lower()]
    
    return filtered
