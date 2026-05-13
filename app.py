import streamlit as st
import os

st.set_page_config(
    page_title="MindCare AI - Healthcare Product",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Apply custom CSS globally
try:
    css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
    if os.path.exists(css_path):
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except Exception:
    pass

# Setup navigation
pages = {
    "Dashboard": [
        st.Page("home.py", title="Home", icon="🏠", default=True),
        st.Page("pages/1_Data_Analysis.py", title="Data Analysis", icon="📊"),
        st.Page("pages/2_Depression_Prediction.py", title="Prediction Engine", icon="🔮"),
        st.Page("pages/3_Visualizations.py", title="Visualizations", icon="📈"),
    ],
    "Information": [
        st.Page("pages/4_About_Project.py", title="About Product", icon="ℹ️"),
        st.Page("pages/5_Image_Gallery.py", title="Image Gallery", icon="🖼️"),
    ]
}

pg = st.navigation(pages)
pg.run()
