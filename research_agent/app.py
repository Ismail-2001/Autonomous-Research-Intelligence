import streamlit as st
import os
import sys

# Add the project root to the python path to allow imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from research_agent.agent.research_agent import run_research_agent
from research_agent.config import settings

# --- UI CONFIGURATION ---
st.set_page_config(
    page_title="InsightEngine AI | Autonomous Researcher",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- PREMIUM CSS ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background: radial-gradient(circle at top right, #1a1c2c, #0d0e15);
    }
    
    .main-header {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(90deg, #ff8a00, #e52e71);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    
    .sidebar .sidebar-content {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
    }
    
    .stButton>button {
        background: linear-gradient(90deg, #4776E6, #8E54E9);
        color: white;
        border: none;
        padding: 0.6rem 2rem;
        border-radius: 12px;
        font-weight: 600;
        transition: transform 0.2s;
    }
    
    .stButton>button:hover {
        transform: scale(1.05);
        color: white;
    }
    
    .info-card {
        background: rgba(255, 255, 255, 0.03);
        padding: 1.5rem;
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2103/2103633.png", width=80)
    st.markdown("<h1 style='font-size: 1.5rem;'>InsightEngine AI</h1>", unsafe_allow_html=True)
    st.divider()
    
    st.markdown("### 🚀 Methodology")
    st.markdown("""
    <div class='info-card'>
    <b>1. Strategic Planning</b><br>Agent analyzes the intent and creates a custom search tree.
    </div>
    <div class='info-card'>
    <b>2. Deep Web Research</b><br>Autonomous browsing and extraction from verified sources.
    </div>
    <div class='info-card'>
    <b>3. Cognitive Synthesis</b><br>Information is cross-referenced for accuracy and depth.
    </div>
    <div class='info-card'>
    <b>4. Executive Reporting</b><br>A structured, citation-rich document is generated.
    </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    st.caption("Powered by Advanced Agentic Workflows")

# --- MAIN CONTENT ---
st.markdown("<h1 class='main-header'>Autonomous Research Intelligence</h1>", unsafe_allow_html=True)
st.markdown("<p style='font-size: 1.2rem; color: #a1a1aa;'>Revolutionizing information gathering with multi-step AI reasoning.</p>", unsafe_allow_html=True)

query = st.text_input("", placeholder="Enter a complex topic (e.g., 'The next 10 years of Fusion Energy commercialization')...")

col1, col2, col3 = st.columns([1, 1, 1])
with col1:
    if st.button("Generate Deep Report"):
        if not query:
            st.warning("Please enter a research objective.")
        else:
            with st.status("🧠 Initializing Neural Researcher...", expanded=True) as status:
                try:
                    # Execute research
                    st.write("🛰️ **Planning** strategic data nodes...")
                    result = run_research_agent(query)
                    
                    status.update(label="✅ Research Synthesized!", state="complete", expanded=False)
                    
                    # --- RESULTS ---
                    st.divider()
                    
                    # Plan display
                    with st.expander("👁️ View Agent's Thinking Strategy"):
                        st.markdown(result.get("plan", "No strategy logs available."))
                    
                    # Findings display
                    st.markdown("### 📊 Key Research Findings")
                    st.info(result.get("findings", "Synthesis in progress..."))
                    
                    # Final Report
                    st.markdown("### 📄 Executive Summary & Full Analysis")
                    st.markdown(result.get("report", "Report generating..."))
                    
                    # Download button
                    report_text = result.get("report", "")
                    if report_text:
                        st.download_button(
                            label="📥 Download Executive Report",
                            data=report_text,
                            file_name=f"InsightEngine_Report_{query.replace(' ', '_')}.md",
                            mime="text/markdown"
                        )
                        
                except Exception as e:
                    status.update(label="⚠️ System Interruption", state="error")
                    st.error(f"Execution Error: {str(e)}")
