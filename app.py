import streamlit as st
import time
from datetime import datetime
import os
from file_processor import FileProcessor
from agent_pipeline import AgentPipeline
from config import Config

# Page configuration
st.set_page_config(
    page_title="Happlicant - Revolutionary Career Ecosystem",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for premium UI
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
        background-color: #fcfaff;
    }

    .main-header {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        padding: 4rem 2rem;
        border-radius: 24px;
        color: white;
        text-align: center;
        margin-bottom: 3rem;
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
        position: relative;
        overflow: hidden;
    }
    
    .main-header::after {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(102, 126, 234, 0.1) 0%, transparent 70%);
        pointer-events: none;
    }

    .card {
        background: white;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.05);
        margin-bottom: 1.5rem;
        border: 1px solid #f0f0f0;
    }
    
    .score-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2.5rem;
        border-radius: 24px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 15px 35px rgba(102, 126, 234, 0.3);
    }

    .score-number {
        font-size: 5rem;
        font-weight: 800;
        line-height: 1;
        letter-spacing: -2px;
    }

    .score-label {
        font-size: 1.2rem;
        opacity: 0.9;
        margin-top: 0.5rem;
        font-weight: 400;
    }

    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 1rem 3rem;
        border-radius: 14px;
        font-weight: 600;
        font-size: 1.1rem;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        width: 100%;
        margin-top: 1rem;
    }
    
    .stButton > button:hover {
        transform: translateY(-4px);
        box-shadow: 0 15px 30px rgba(102, 126, 234, 0.4);
        color: white;
    }
    
    .feedback-email {
        background-color: #ffffff;
        padding: 3rem;
        border-radius: 24px;
        border-left: 8px solid #667eea;
        font-family: 'Outfit', sans-serif;
        line-height: 1.8;
        white-space: pre-wrap;
        box-shadow: 0 10px 40px rgba(0,0,0,0.03);
        color: #2d3748;
    }

    .agent-pill {
        display: inline-block;
        padding: 0.5rem 1.2rem;
        border-radius: 50px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-right: 0.6rem;
        margin-bottom: 0.6rem;
        transition: all 0.3s ease;
    }

    .pill-active { background-color: #e0e7ff; color: #4338ca; border: 1px solid #c7d2fe; }
    .pill-done { background-color: #dcfce7; color: #15803d; border: 1px solid #bbf7d0; box-shadow: 0 2px 5px rgba(21, 128, 61, 0.1); }

    .upload-container {
        padding: 1.5rem;
        border-radius: 16px;
        border: 2px dashed #e2e8f0;
        background-color: #f8fafc;
        transition: all 0.3s ease;
    }
    
    .upload-container:hover {
        border-color: #667eea;
        background-color: #f1f5f9;
    }

    /* PREMIUM HAPPI UI COMPONENTS */
    .happi-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 30px;
        box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.15);
        overflow: hidden;
        display: flex;
        flex-direction: column;
        border: 1px solid rgba(255, 255, 255, 0.3);
        margin-top: 1rem;
        margin-bottom: 2rem;
        animation: slideUp 0.6s cubic-bezier(0.16, 1, 0.3, 1);
    }

    @keyframes slideUp {
        from { transform: translateY(30px); opacity: 0; }
        to { transform: translateY(0); opacity: 1; }
    }

    .happi-header {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        padding: 2.5rem;
        color: white;
        position: relative;
        overflow: hidden;
    }

    .happi-header::before {
        content: '';
        position: absolute;
        top: -50px;
        right: -50px;
        width: 150px;
        height: 150px;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 50%;
    }

    .happi-character {
        width: 110px;
        height: 110px;
        filter: drop-shadow(0 10px 15px rgba(0,0,0,0.1));
        animation: float 4s ease-in-out infinite;
    }

    @keyframes float {
        0%, 100% { transform: translateY(0) rotate(-1deg); }
        50% { transform: translateY(-12px) rotate(1deg); }
    }

    .happi-eyes {
        animation: blink 4.5s ease-in-out infinite;
        transform-origin: center;
    }

    @keyframes blink {
        0%, 90%, 94%, 100% { transform: scaleY(1); }
        92% { transform: scaleY(0.05); }
    }

    .happi-mouth {
        animation: jitter 0.5s ease-in-out infinite;
        opacity: 0.9;
    }

    @keyframes jitter {
        0%, 100% { transform: scaleX(1); }
        50% { transform: scaleX(1.1); }
    }

    /* Custom Chat Bubbles */
    [data-testid="stChatMessage"] {
        padding: 1.5rem;
        border-radius: 20px;
        margin-bottom: 1rem;
        border: 1px solid #f0f0f0;
        transition: all 0.3s ease;
    }

    [data-testid="stChatMessage"]:hover {
        transform: scale(1.01);
        box-shadow: 0 5px 15px rgba(0,0,0,0.05);
    }

    .user-bubble {
        background: #f8faff;
        border-left: 5px solid #6366f1;
        margin-left: 2rem;
    }

    .assistant-bubble {
        background: #ffffff;
        border-left: 5px solid #8b5cf6;
        margin-right: 2rem;
    }

    .chat-timestamp {
        font-size: 0.7rem;
        color: #94a3b8;
        margin-top: 0.5rem;
        display: block;
    }

    .happi-pulse {
        width: 10px;
        height: 10px;
        background: #10b981;
        border-radius: 50%;
        display: inline-block;
        margin-right: 8px;
        box-shadow: 0 0 12px #10b981;
        animation: pulseDot 1.5s infinite;
    }

    @keyframes pulseDot {
        0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7); }
        70% { transform: scale(1); box-shadow: 0 0 0 10px rgba(16, 185, 129, 0); }
        100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }
    }

</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'pipeline_results' not in st.session_state:
    st.session_state.pipeline_results = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# Sidebar
with st.sidebar:
    st.markdown("# 🤖 Happlicant")
    st.markdown("### Revolutionary Career Ecosystem")
    st.info("Transforming rejection into growth through 4-Agent Gap Analysis and Emotional AI Coaching.")
    
    st.markdown("---")
    st.markdown("### 🧬 Pipeline Status")
    
    agents = ["Data Extraction", "Market Benchmark", "Gap Analysis Matrix", "Empathetic Generator"]
    for i, agent in enumerate(agents):
        status = "pill-done" if st.session_state.pipeline_results else "pill-active"
        st.markdown(f'<div class="agent-pill {status}">Agent {i+1}: {agent}</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🏆 Core Features")
    st.success("✅ 3-Doc Gap Analysis")
    st.success("✅ Emotional AI Coach (Happi)")
    st.success("✅ Skills Passport Ready")
    st.success("✅ Growth-First Feedback")

    if st.button("🔄 Reset Ecosystem"):
        st.session_state.pipeline_results = None
        st.session_state.chat_history = []
        st.rerun()

# Main Header
st.markdown("""
<div class="main-header">
    <h1 style="font-size: 3.5rem; font-weight: 800; margin-bottom: 0.5rem;">🤖 Happlicant</h1>
    <p style="font-size: 1.4rem; opacity: 0.9; font-weight: 300;">Turning Rejection into your Greatest Growth Opportunity</p>
    <div style="margin-top: 1.5rem; display: flex; justify-content: center; gap: 1rem;">
        <span style="background: rgba(255,255,255,0.1); padding: 0.5rem 1rem; border-radius: 50px; font-size: 0.8rem;">3-Document Comparison</span>
        <span style="background: rgba(255,255,255,0.1); padding: 0.5rem 1rem; border-radius: 50px; font-size: 0.8rem;">Emotional AI Coaching</span>
        <span style="background: rgba(255,255,255,0.1); padding: 0.5rem 1rem; border-radius: 50px; font-size: 0.8rem;">Gap Analysis</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Step 1: Upload — 3 slots for 3-doc logic
st.markdown("## 📤 Phase 1: Knowledge Ingestion")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 📄 Job Description")
    jd_file = st.file_uploader("Upload JD", type=['pdf', 'docx', 'txt'], key="jd")

with col2:
    st.markdown("### 📋 Your Resume (Rejected)")
    rejected_file = st.file_uploader("Upload Your Resume", type=['pdf', 'docx', 'txt'], key="rejected")

with col3:
    st.markdown("### 🏆 Benchmark CV (Selected)")
    selected_file = st.file_uploader("Upload Comparison CV", type=['pdf', 'docx', 'txt'], key="selected", help="Upload the resume of someone who got hired or a benchmark resume.")

# Step 2: Details
st.markdown("---")
st.markdown("## ⚙️ Phase 2: Context Configuration")
c1, c2 = st.columns(2)
with c1:
    job_title = st.text_input("Target Role", placeholder="e.g. Senior Software Engineer")
with c2:
    company_name = st.text_input("Target Company", placeholder="e.g. Google, Meta, or Tech Startup")

# Action Button
st.markdown("---")
if st.button("🚀 Run Revolutionary Gap Analysis"):
    if jd_file and rejected_file and selected_file:
        with st.status("🧠 Initializing 4-Agent Synergetic Workflow...", expanded=True) as status:
            try:
                processor = FileProcessor()
                
                # 1. Extraction & Anonymization
                st.write("📁 Agent 1: Extracts and Anonymizing candidate data...")
                jd_text = processor.extract_text(jd_file)
                rejected_text = processor.anonymize_text(processor.extract_text(rejected_file))
                selected_text = processor.anonymize_text(processor.extract_text(selected_file))
                time.sleep(0.5)

                # 2. Pipeline Execution
                st.write("📋 Agent 2: Mapping market requirements & JD traits...")
                st.write("⚖️ Agent 3: Building the Comparative Gap Matrix...")
                st.write("💌 Agent 4: Generating Empathetic Growth Feedback...")

                pipeline = AgentPipeline()
                results = pipeline.run_full_pipeline(
                    jd_text=jd_text,
                    rejected_text=rejected_text,
                    selected_text=selected_text,
                    job_title=job_title,
                    company_name=company_name
                )
                
                st.session_state.pipeline_results = results
                status.update(label="✅ Analysis Success! Ecosystem Updated.", state="complete", expanded=False)
                st.balloons()

            except Exception as e:
                st.error(f"Ecosystem Failure: {str(e)}")
                status.update(label="❌ Pipeline Failed", state="error")
    else:
        st.warning("⚠️ Revolutionary Analysis requires all 3 documents: JD, Rejected Resume, and Selected Resume.")

# Step 3: Results
if st.session_state.pipeline_results:
    st.markdown("---")
    st.markdown("## 💎 Phase 3: Insights & Coaching")
    
    res = st.session_state.pipeline_results

    # Extract score
    import re
    score_match = re.search(r'OVERALL SCORE:\s*\[?(\d+(?:\.\d+)?)/10\]?', res["agent3_output"])
    score = score_match.group(1) if score_match else "Analyzed"

    # Score card
    st.markdown(f"""
    <div class="score-card">
        <div class="score-number">🏆 {score}/10</div>
        <div class="score-label">Competency Alignment Score vs. Selected Candidate</div>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["💌 Growth Plan", "🧬 Gap Matrix", "🌟 Coach Happi"])
    
    with tab1:
        st.markdown("### 💌 Transformative Feedback Report")
        st.markdown(f'<div class="feedback-email">{res["final_feedback"]}</div>', unsafe_allow_html=True)
        st.download_button("📥 Download Growth Plan", res["final_feedback"], file_name=f"happlicant_{job_title}_growth_plan.txt")

    with tab2:
        col_res1, col_res2 = st.columns(2)
        with col_res1:
            st.markdown("#### 🔍 JD Requirements Analysis")
            st.markdown(res["agent2_output"])
        with col_res2:
            st.markdown("#### ⚖️ Comparative Gap Analysis (Rejected vs Selected)")
            st.markdown(res["agent3_output"])

    with tab3:
        st.markdown(f"""
        <div class="happi-container">
            <div class="happi-header">
                <div style="display: flex; align-items: center; gap: 25px; position: relative; z-index: 2;">
                    <svg class="happi-character" viewBox="0 0 100 100">
                        <!-- Glow Aura -->
                        <circle cx="50" cy="50" r="48" fill="rgba(255,255,255,0.15)">
                            <animate attributeName="r" values="45;49;45" dur="4s" repeatCount="indefinite" />
                        </circle>
                        <!-- Main Body -->
                        <circle cx="50" cy="50" r="40" fill="white" />
                        <!-- Decorative Gradient/Inner Shadow -->
                        <circle cx="50" cy="50" r="38" fill="url(#happiGradient)" opacity="0.1" />
                        <defs>
                            <linearGradient id="happiGradient" x1="0%" y1="0%" x2="100%" y2="100%">
                                <stop offset="0%" style="stop-color:#6366f1;stop-opacity:1" />
                                <stop offset="100%" style="stop-color:#a855f7;stop-opacity:1" />
                            </linearGradient>
                        </defs>
                        <!-- Eyes -->
                        <g class="happi-eyes">
                            <circle cx="35" cy="45" r="6" fill="#1e1b4b" />
                            <circle cx="65" cy="45" r="6" fill="#1e1b4b" />
                            <!-- Sparkle -->
                            <circle cx="37" cy="43" r="2" fill="white" />
                            <circle cx="67" cy="43" r="2" fill="white" />
                        </g>
                        <!-- Mouth (Animated) -->
                        <path class="happi-mouth" d="M35 65 Q50 78 65 65" stroke="#1e1b4b" stroke-width="3" fill="none" stroke-linecap="round" />
                    </svg>
                    <div>
                        <div style="display: flex; align-items: center; gap: 10px;">
                            <h2 style="margin: 0; color: white; font-weight: 700; letter-spacing: -0.5px;">Happi</h2>
                            <span style="background: rgba(255,255,255,0.2); padding: 2px 8px; border-radius: 6px; font-size: 0.65rem; font-weight: 700; text-transform: uppercase;">AI Coach</span>
                        </div>
                        <p style="margin: 4px 0 0 0; color: rgba(255,255,255,0.8); font-size: 0.95rem; font-weight: 300;">"Let's turn that 'No' into a 'Go'!"</p>
                        <div style="margin-top: 12px; display: flex; align-items: center;">
                            <span class="happi-pulse"></span>
                            <span style="font-size: 0.8rem; font-weight: 600; color: rgba(255,255,255,0.9);">Online & Ready</span>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        chat_container = st.container()
        
        with chat_container:
            if not st.session_state.chat_history:
                st.markdown(f"""
                <div class="assistant-bubble" style="padding: 20px; border-radius: 20px; margin-bottom: 2rem; border: 1px solid #eef2ff; color: #1a202c;">
                    <b>Happi:</b> Hey! I've been looking over your analysis. You have some incredible strengths, but I see a few gaps where we can really level up your profile for <b>{company_name or 'the role'}</b>. 🚀<br><br>
                    How are you feeling about the feedback? Let's turn these gaps into your next victory!
                    <span class="chat-timestamp">{datetime.now().strftime("%H:%M")}</span>
                </div>
                """, unsafe_allow_html=True)
            
            for msg in st.session_state.chat_history:
                bubble_class = "user-bubble" if msg["role"] == "user" else "assistant-bubble"
                name = "You" if msg["role"] == "user" else "Happi 🌟"
                st.markdown(f"""
                <div class="{bubble_class}" style="padding: 1.5rem; border-radius: 20px; margin-bottom: 1rem; position: relative;">
                    <b style="color: #4f46e5;">{name}:</b><br>
                    {msg["content"]}
                    <span class="chat-timestamp">{datetime.now().strftime("%H:%M")}</span>
                </div>
                """, unsafe_allow_html=True)
        
        if prompt := st.chat_input("Ask Happi anything about your gap analysis..."):
            st.session_state.chat_history.append({"role": "user", "content": prompt})
            
            try:
                # Call Happi logic (Agent 5)
                # We do this here so it's ready for the next render
                pipeline = AgentPipeline()
                from agent_prompts import HAPPI_SYSTEM_PROMPT
                
                # Augment system prompt with context
                contextual_happi = HAPPI_SYSTEM_PROMPT + f"\n\nCONTEXT OF ANALYSIS:\n{res['agent3_output'][:1500]}"
                
                response = pipeline.call_llm(contextual_happi, prompt)
                st.session_state.chat_history.append({"role": "assistant", "content": response})
            except Exception as e:
                st.session_state.chat_history.append({"role": "assistant", "content": "I'm feeling a bit disconnected from the ecosystem right now. Please try again! 😊"})
            
            st.rerun()

else:
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.info("💡 **Getting Started:** Upload the JD, your resume, and a benchmark resume (or a selected candidate's one) to trigger the synergetic gap analysis.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #a0aec0; font-size: 0.9rem; padding: 3rem;">
    <b>Happlicant Revolutionary Ecosystem</b><br>
    Breaking the "Silence of Rejection" through Generative AI transparency.<br>
    Made with ❤️ for Candidates Worldwide
</div>
""", unsafe_allow_html=True)
