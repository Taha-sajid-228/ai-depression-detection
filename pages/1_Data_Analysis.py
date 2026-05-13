import streamlit as st
import pandas as pd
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

st.markdown("<h1 class='gradient-text'>📊 Dataset Analysis</h1>", unsafe_allow_html=True)
st.markdown("Explore the core **Student Depression Dataset** used to engineer our machine learning models. View structural properties, identify missing values, and analyze descriptive statistics.")

@st.cache_data
def load_data():
    df = pd.read_csv('Student Depression Dataset.csv')
    return df

try:
    df = load_data()
    
    st.markdown("---")
    st.markdown("### 📋 Raw Dataset Overview")
    st.dataframe(df.head(100), use_container_width=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 📐 Structural Integrity")
        
        st.info(f"**Total Records:** `{df.shape[0]}` | **Total Features:** `{df.shape[1]}`")
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("#### 🧬 Data Types Distribution")
        st.dataframe(pd.DataFrame(df.dtypes, columns=['Data Type']).astype(str), use_container_width=True)
        
    with col2:
        st.markdown("#### 🔍 Missing Value Analysis")
        missing_values = df.isnull().sum()
        missing_values = missing_values[missing_values > 0]
        if not missing_values.empty:
            st.warning("Data anomalies detected: Missing values present.")
            st.dataframe(pd.DataFrame(missing_values, columns=['Missing Count']), use_container_width=True)
        else:
            st.success("✅ **Perfect Integrity:** No missing values detected across all features.")
            
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("#### 📈 Descriptive Statistics (Numerical)")
        st.dataframe(df.describe().T, use_container_width=True)
        
except FileNotFoundError:
    st.error("🚨 Dataset file 'Student Depression Dataset.csv' not found. Please ensure it is present in the root directory.")
