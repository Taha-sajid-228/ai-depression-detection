import streamlit as st
import os

# Apply custom CSS
try:
    css_path = os.path.join(os.path.dirname(__file__), "..", "assets", "style.css")
    if not os.path.exists(css_path):
        css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except FileNotFoundError:
    pass

st.markdown("<h1 class='gradient-text'>ℹ️ About MindCare AI</h1>", unsafe_allow_html=True)
st.markdown("Learn more about the vision, technology, and architecture behind the MindCare AI platform.")
st.markdown("---")

tab1, tab2 = st.tabs(["🚀 Product Overview", "⚙️ Technology & Model"])

with tab1:
    st.markdown("### 🎯 Our Mission")
    st.markdown("""
    **MindCare AI** is a cutting-edge healthcare analytics platform developed to analyze and predict the likelihood of depression among students. 
    By leveraging data from academic pressure, lifestyle choices, demographic factors, and financial stress, our system aims to proactively identify high-risk profiles.
    
    Early identification is critical in promoting mental health awareness and providing timely interventions within educational environments.
    """)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.info("""
        #### 💡 Why This Matters
        Mental health is a growing concern globally. Students face unprecedented levels of academic and social pressure.
        This tool serves as an analytical companion for educational institutions and healthcare providers to understand underlying stressors.
        """)
    with col2:
        st.warning("""
        #### ⚠️ Disclaimer
        This platform is an analytical tool intended for educational and informational purposes only. 
        It **does not** provide medical diagnoses and is not a substitute for professional medical advice or treatment.
        """)

with tab2:
    st.markdown("### 🔬 Technical Architecture")
    
    tech_col1, tech_col2 = st.columns(2)
    with tech_col1:
        st.markdown("""
        #### 💻 Tech Stack
        - **Frontend UI/UX**: Streamlit, Custom HTML/CSS
        - **Data Processing**: Pandas, NumPy
        - **Machine Learning**: Scikit-learn (Random Forest Pipeline)
        - **Visualizations**: Plotly Express, Plotly Graph Objects
        """)
        
    with tech_col2:
        st.markdown("""
        #### 🤖 Machine Learning Pipeline
        - **Algorithm**: `RandomForestClassifier`
        - **Preprocessing**: Robust pipeline handling both numerical and categorical imputations (`SimpleImputer`), scaling (`StandardScaler`), and one-hot encoding.
        - **Accuracy**: Achieved ~92.5% training accuracy.
        """)
        
    st.markdown("---")
    st.markdown("#### 🔄 Future Roadmap")
    st.markdown("""
    - Integration with real-time health systems.
    - Deep Learning models (Neural Networks) for complex pattern recognition.
    - Automated reports for proactive mental health management.
    """)

st.markdown("<br><br>", unsafe_allow_html=True)
# Footer
st.markdown("""
    <div style="text-align: center; padding: 20px; color: #64748b; border-top: 1px solid #334155;">
        <p>MindCare AI Healthcare Product • © 2026</p>
    </div>
""", unsafe_allow_html=True)
