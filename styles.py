import streamlit as st

def load_css():
    st.markdown("""
    <style>
        .main-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 2rem;
            border-radius: 15px;
            margin-bottom: 2rem;
            text-align: center;
            color: white;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        }

        .wisdom-card {
            background: linear-gradient(145deg, rgb(193 172 172 / 20%), rgb(38, 39, 48));
            padding: 1.5rem;
            border-radius: 15px;
            margin: 1rem 0;
            border-left: 5px solid #667eea;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            transition: transform 0.3s ease;
        }
        
        .wisdom-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 4px 20px rgba(0,0,0,0.15);
        }
        
        .stat-box {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            padding: 1.5rem;
            border-radius: 12px;
            text-align: center;
            margin: 0.5rem;
            box-shadow: 0 3px 15px rgba(0,0,0,0.1);
        }
        
        .upload-section {
            background-color: #f8f9fa;
            padding: 2rem;
            border-radius: 15px;
            border: 2px dashed #667eea;
            margin: 1rem 0;
        }
        
        .success-message {
            background: linear-gradient(90deg, #56ab2f, #a8e6cf);
            color: white;
            padding: 1rem;
            border-radius: 10px;
            text-align: center;
            margin: 1rem 0;
        }
                
        
    </style>
    """, unsafe_allow_html=True)
