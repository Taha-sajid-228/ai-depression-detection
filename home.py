import streamlit as st
import os

# Apply custom CSS
try:
    css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except FileNotFoundError:
    pass

# Hero Section
st.markdown("<h1 class='gradient-text' style='text-align: center; font-size: 3.5rem; padding-bottom: 0;'>🧠 MindCare AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 1.2rem; color: #94a3b8; margin-bottom: 2rem;'>Advanced Healthcare Dashboard for Student Mental Health Analytics</p>", unsafe_allow_html=True)

st.markdown("---")

col_text, col_img = st.columns([1.5, 1])

with col_text:
    st.markdown("""
    ### Welcome to the Future of Mental Health Analytics
    
    MindCare AI integrates **machine learning** with **interactive data visualization** to provide deep insights into the factors contributing to student depression. 
    Our system is designed to identify high-risk profiles based on demographic, academic, and lifestyle data.
    
    #### 🌟 Key Capabilities
    - 📊 **Deep Data Analysis**: Explore the underlying factors and statistics.
    - 🔮 **Real-time Prediction**: Evaluate individual profiles using our trained ML models.
    - 📈 **Dynamic Visualizations**: Discover correlations and trends visually.
    - 💡 **Actionable Insights**: Get automated recommendations based on prediction outcomes.
    """)
    
with col_img:
    st.info("""
    **Getting Started:**
    
    Navigate using the sidebar to explore the platform:
    1. Check **Data Analysis** for dataset stats.
    2. Try the **Prediction Engine**.
    3. View **Visualizations** for deeper insights.
    4. Learn more in **About Product**.
    """)

st.markdown("<br>", unsafe_allow_html=True)

# Dashboard Metrics
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
        <div class="metric-card">
            <h3>Total Records</h3>
            <h2>27,901</h2>
        </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
        <div class="metric-card">
            <h3>Features Analyzed</h3>
            <h2>17</h2>
        </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
        <div class="metric-card">
            <h3>Model Accuracy</h3>
            <h2>92.5%</h2>
        </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown("""
        <div class="metric-card">
            <h3>Depression Rate</h3>
            <h2>58.5%</h2>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# Footer
st.markdown("""
    <div style="text-align: center; padding: 20px; color: #64748b; border-top: 1px solid #334155; margin-top: 50px;">
        <p>MindCare AI Healthcare Product v1.0 • Enterprise Edition</p>
    </div>
""", unsafe_allow_html=True)
