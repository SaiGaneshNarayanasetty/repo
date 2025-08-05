import streamlit as st
import time
import os
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Configurable Agents Automation",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for modern styling
st.markdown("""
<style>
    /* Main container styling */
    .main {
        padding-top: 2rem;
    }
    
    /* Header styling */
    .header-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    }
    
    .header-title {
        color: white;
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .header-subtitle {
        color: rgba(255,255,255,0.9);
        font-size: 1.2rem;
        font-weight: 300;
    }
    
    /* Upload section styling */
    .upload-section {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 5px 20px rgba(0,0,0,0.08);
        margin-bottom: 2rem;
        border: 1px solid #e0e6ed;
    }
    
    /* File status styling */
    .file-status {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        border-left: 4px solid #28a745;
    }
    
    .file-name {
        font-weight: 600;
        color: #2c3e50;
    }
    
    .file-size {
        color: #6c757d;
        font-size: 0.9rem;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 25px;
        font-weight: 600;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
    }
    
    /* Loader styling */
    .loader-container {
        text-align: center;
        padding: 2rem;
        background: linear-gradient(135deg, #ffeaa7 0%, #fab1a0 100%);
        border-radius: 15px;
        margin: 2rem 0;
    }
    
    .loader-text {
        font-size: 1.5rem;
        font-weight: 600;
        color: #2d3436;
        margin-top: 1rem;
    }
    
    /* Footer styling */
    .footer {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background: linear-gradient(135deg, #2d3436 0%, #636e72 100%);
        color: white;
        text-align: center;
        padding: 1rem;
        font-weight: 500;
        z-index: 999;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'uploaded_files' not in st.session_state:
    st.session_state.uploaded_files = []
if 'automation_started' not in st.session_state:
    st.session_state.automation_started = False
if 'automation_complete' not in st.session_state:
    st.session_state.automation_complete = False

# Header
st.markdown("""
<div class="header-container">
    <div class="header-title">🤖 Configurable Agents Automation</div>
    <div class="header-subtitle">Upload your PDFs and let AI agents automate your workflows</div>
</div>
""", unsafe_allow_html=True)

# Main content area
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    # Upload section
    st.markdown('<div class="upload-section">', unsafe_allow_html=True)
    st.markdown("### 📁 Upload PDF Files")
    
    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=['pdf'],
        accept_multiple_files=True,
        help="Upload one or more PDF files to process"
    )
    
    # Display upload status
    if uploaded_files:
        st.markdown("### ✅ Upload Status")
        st.session_state.uploaded_files = uploaded_files
        
        for i, file in enumerate(uploaded_files):
            file_size = len(file.getvalue()) / 1024  # Size in KB
            
            st.markdown(f"""
            <div class="file-status">
                <div class="file-name">📄 {file.name}</div>
                <div class="file-size">Size: {file_size:.1f} KB | Status: ✅ Uploaded Successfully</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Automation section
    if uploaded_files:
        st.markdown("### 🚀 Ready for Automation")
        
        if not st.session_state.automation_started:
            if st.button("🤖 Automate", key="automate_btn"):
                st.session_state.automation_started = True
                st.rerun()
        
        # Show loader when automation is started
        if st.session_state.automation_started and not st.session_state.automation_complete:
            st.markdown("""
            <div class="loader-container">
                <div style="font-size: 3rem;">⚙️</div>
                <div class="loader-text">🔄 Automation Started</div>
                <div style="margin-top: 1rem; color: #636e72;">Processing your files...</div>
            </div>
            """, unsafe_allow_html=True)
            
            # Simulate automation process
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            for i in range(101):
                progress_bar.progress(i)
                if i < 30:
                    status_text.text(f'📖 Reading PDF files... {i}%')
                elif i < 60:
                    status_text.text(f'🧠 Analyzing content... {i}%')
                elif i < 90:
                    status_text.text(f'🤖 Configuring agents... {i}%')
                else:
                    status_text.text(f'✨ Finalizing automation... {i}%')
                time.sleep(0.05)
            
            st.session_state.automation_complete = True
            st.success("🎉 Automation completed successfully!")
            
            # Reset button
            if st.button("🔄 Start New Automation"):
                st.session_state.automation_started = False
                st.session_state.automation_complete = False
                st.session_state.uploaded_files = []
                st.rerun()
    
    else:
        st.markdown("""
        <div style="text-align: center; padding: 2rem; color: #6c757d;">
            <div style="font-size: 3rem; margin-bottom: 1rem;">📤</div>
            <div style="font-size: 1.2rem;">Upload PDF files to get started</div>
        </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="footer">
    Built by Kodryx AI ✨
</div>
""", unsafe_allow_html=True)

# Add some bottom padding to account for fixed footer
st.markdown('<div style="height: 80px;"></div>', unsafe_allow_html=True)