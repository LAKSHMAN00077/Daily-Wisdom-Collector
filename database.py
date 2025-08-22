import sqlite3
import base64
from datetime import datetime
import streamlit as st

def init_db():
    """Initialize the SQLite database"""
    conn = sqlite3.connect('wisdom.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS wisdom
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  image_data TEXT,
                  wisdom_text TEXT,
                  language TEXT,
                  source TEXT,
                  category TEXT,
                  timestamp TEXT,
                  likes INTEGER DEFAULT 0)''')
    conn.commit()
    conn.close()

def save_wisdom(image_data, wisdom_text, language, source, category):
    """Save wisdom entry to database"""
    conn = sqlite3.connect('wisdom.db')
    c = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Convert image to base64 string for storage
    if image_data:
        image_b64 = base64.b64encode(image_data.read()).decode()
        image_data.seek(0)  # Reset file pointer
    else:
        image_b64 = None
    
    c.execute('''INSERT INTO wisdom 
                 (image_data, wisdom_text, language, source, category, timestamp)
                 VALUES (?, ?, ?, ?, ?, ?)''',
              (image_b64, wisdom_text, language, source, category, timestamp))
    
    conn.commit()
    conn.close()
    return True

def get_all_wisdom():
    """Retrieve all wisdom entries"""
    conn = sqlite3.connect('wisdom.db')
    c = conn.cursor()
    c.execute('SELECT * FROM wisdom ORDER BY timestamp DESC')
    results = c.fetchall()
    conn.close()
    return results

def get_wisdom_by_category(category):
    """Get wisdom filtered by category"""
    conn = sqlite3.connect('wisdom.db')
    c = conn.cursor()
    c.execute('SELECT * FROM wisdom WHERE category = ? ORDER BY timestamp DESC', (category,))
    results = c.fetchall()
    conn.close()
    return results
