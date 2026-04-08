"""
Scam Detection Tool - Streamlit Application
MVP - Online Scam Content Detection
"""

import streamlit as st
import pandas as pd
from nlp_preprocessing import NLPPreprocessor
from rule_based_detector import RuleBasedDetector

# Try to import scikit-learn, fall back to simple implementation
try:
    from ml_detector import MLDetector
    USE_SKLEARN = True
except ImportError:
    from simple_ml_detector import SimpleMLDetector as MLDetector
    USE_SKLEARN = False

from sample_data import get_sample_training_data
import os


# Page configuration
st.set_page_config(
    page_title="Scam Detection Tool",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 20px;
    }
    .stTitle {
        color: #1f77b4;
    }
    .metric-box {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
    }
    .scam-result {
        background-color: #ffcccc;
        padding: 15px;
        border-radius: 8px;
        border-left: 5px solid #ff0000;
    }
    .safe-result {
        background-color: #ccffcc;
        padding: 15px;
        border-radius: 8px;
        border-left: 5px solid #00cc00;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
if 'preprocessor' not in st.session_state:
    st.session_state.preprocessor = NLPPreprocessor()

if 'rule_detector' not in st.session_state:
    st.session_state.rule_detector = RuleBasedDetector()

if 'ml_detector' not in st.session_state:
    st.session_state.ml_detector = MLDetector()
    # Auto-train model if not exists
    if not st.session_state.ml_detector.load_model():
        with st.spinner('Training ML model for the first time...'):
            texts, labels = get_sample_training_data()
            st.session_state.ml_detector.train(texts, labels)


# Application title
st.markdown("# 🛡️ Scam Detection Tool")
st.markdown("### Detect Online Scam Content")
st.markdown("---")

# Sidebar - Information
with st.sidebar:
    st.markdown("## ℹ️ Information")
    st.markdown("""
    **Goal:** Detect scam content using:
    - ✅ Rule-based Method
    - ✅ Machine Learning Method
    
    **Technology:**
    - NLP Preprocessing
    - Simple Naive Bayes
    
    **Model Status:**
    """)
    
    if st.session_state.ml_detector.is_trained:
        st.success("✅ ML Model Trained")
    else:
        st.warning("⚠️ ML Model Not Trained")


# Main Content
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("## 📝 Enter Content to Check")
    
    # Input text area
    input_text = st.text_area(
        "Enter message, email, or post to analyze:",
        placeholder="Example: Congratulations you have won 1 million dollars!",
        height=150,
        key="input_text"
    )
    
    # Analysis buttons
    col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 2])
    
    with col_btn1:
        analyze_button = st.button("🔍 Analyze", use_container_width=True, key="analyze_btn")
    
    with col_btn2:
        clear_button = st.button("🗑️ Clear", use_container_width=True, key="clear_btn")
    
    with col_btn3:
        st.info("Click 'Analyze' button to start checking", icon="ℹ️")

with col2:
    st.markdown("## 📊 Instructions")
    st.markdown("""
    1. Enter content to check
    2. Click 'Analyze'
    3. View results from both methods
    4. Compare confidence levels
    
    **Note:** Data is not stored.
    """)


# Process analysis
if analyze_button and input_text.strip():
    st.markdown("---")
    st.markdown("## 📈 Analysis Results")
    
    with st.spinner("Processing..."):
        # Preprocess
        preprocessed_text = st.session_state.preprocessor.preprocess_to_string(input_text)
        
        # Rule-based detection
        rule_result = st.session_state.rule_detector.detect(input_text)
        
        # ML detection
        ml_result = st.session_state.ml_detector.detect(preprocessed_text)
    
    # Display results
    col1, col2 = st.columns(2)
    
    # Rule-based Result
    with col1:
        st.markdown("### 📋 Rule-based Method")
        
        is_scam_rule = rule_result['is_scam']
        result_emoji = "🚨" if is_scam_rule else "✅"
        
        st.markdown(f"**{result_emoji} Conclusion:** {rule_result['label']}")
        
        # Metrics
        col_m1, col_m2, col_m3 = st.columns(3)
        with col_m1:
            st.metric("Score", f"{rule_result['score']}")
        with col_m2:
            st.metric("Threshold", "3")
        with col_m3:
            st.metric("Confidence", f"{rule_result['confidence']:.0%}")
        
        # Keywords found
        if rule_result['keywords_found']:
            st.markdown("**🔑 Suspicious Keywords Found:**")
            keywords_text = ", ".join([f"*{kw}*" for kw in rule_result['keywords_found']])
            st.markdown(f"{len(rule_result['keywords_found'])} keywords: {keywords_text}")
        else:
            st.markdown("**🔑 Suspicious Keywords:** None detected")
    
    # ML Result
    with col2:
        st.markdown("### 🤖 Machine Learning Method")
        
        is_scam_ml = ml_result['is_scam']
        result_emoji_ml = "🚨" if is_scam_ml else "✅"
        
        st.markdown(f"**{result_emoji_ml} Conclusion:** {ml_result['label']}")
        
        # Metrics
        col_m1, col_m2, col_m3 = st.columns(3)
        with col_m1:
            st.metric("Scam Probability", f"{ml_result['probability']:.1%}")
        with col_m2:
            st.metric("Confidence", f"{ml_result['confidence']:.1%}")
        with col_m3:
            st.metric("Status", "Scam" if is_scam_ml else "Safe")
        
        st.markdown("**📊 Probability Distribution:**")
        prob_data = {
            "Class": ["Not Scam", "Scam"],
            "Probability": [1 - ml_result['probability'], ml_result['probability']]
        }
        st.bar_chart(pd.DataFrame(prob_data).set_index("Class"))
    
    # Comparison
    st.markdown("---")
    st.markdown("### 🔄 Method Comparison")
    
    comparison_data = {
        "Metric": ["Conclusion", "Confidence", "Data Independent", "Speed"],
        "Rule-based": [
            rule_result['label'],
            f"{rule_result['confidence']:.1%}",
            "Yes ✅",
            "Fast ⚡"
        ],
        "ML": [
            ml_result['label'],
            f"{ml_result['confidence']:.1%}",
            "Needs Training ⚙️",
            "Fast ⚡"
        ]
    }
    
    comparison_df = pd.DataFrame(comparison_data)
    st.dataframe(comparison_df, use_container_width=True, hide_index=True)
    
    # Final conclusion
    st.markdown("---")
    st.markdown("### 🎯 Final Conclusion")
    
    both_scam = is_scam_rule and is_scam_ml
    both_safe = not is_scam_rule and not is_scam_ml
    
    if both_scam:
        st.error("🚨 **WARNING:** Both methods detected scam. Be careful!")
    elif both_safe:
        st.success("✅ **SAFE:** Both methods confirmed this is normal content.")
    else:
        st.warning("⚠️ **UNCERTAIN:** Methods disagree. Please review carefully.")
    
    # Preprocessed text
    with st.expander("📄 View Preprocessed Text"):
        st.text_area(
            "Preprocessed text:",
            value=preprocessed_text,
            disabled=True,
            height=100
        )


elif clear_button:
    st.rerun()

elif analyze_button and not input_text.strip():
    st.error("⚠️ Please enter content to check!")


# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #888888; font-size: 12px;'>
    Scam Detection Tool MVP | Phát hiện lừa đảo trực tuyến
</div>
""", unsafe_allow_html=True)
