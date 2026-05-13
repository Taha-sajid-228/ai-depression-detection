import streamlit as st
import pandas as pd
import joblib
import os
import io

# Apply custom CSS
try:
    css_path = os.path.join(os.path.dirname(__file__), "..", "assets", "style.css")
    if not os.path.exists(css_path):
        css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except FileNotFoundError:
    pass

st.markdown("<h1 class='gradient-text'>🔮 Prediction Engine</h1>", unsafe_allow_html=True)
st.markdown("Enter student parameters below to run the prediction model. Please ensure all fields are correctly filled for an accurate assessment.")

@st.cache_resource
def load_ml_components():
    try:
        model = joblib.load('models/depression_model_pipeline.pkl')
        model_info = joblib.load('models/model_info.pkl')
        return model, model_info
    except Exception as e:
        st.error(f"Failed to load model files: {str(e)}\nPlease run scripts/train_model.py first.")
        return None, None

model, model_info = load_ml_components()

if model and model_info:
    num_cols = model_info['numerical_cols']
    cat_cols = model_info['categorical_cols']
    uniques = model_info['unique_values']
    
    with st.form("prediction_form"):
        st.markdown("### 📋 Student Profile Data")
        st.markdown("---")
        
        # Row 1
        col1, col2, col3 = st.columns(3)
        input_data = {}
        
        with col1:
            st.markdown("#### 👤 Demographics")
            input_data['Age'] = st.number_input("Age", min_value=15, max_value=60, value=20, help="Student's age in years")
            input_data['Gender'] = st.selectbox("Gender", options=uniques['Gender'], help="Select student's gender")
            input_data['City'] = st.selectbox("City", options=uniques['City'])
            input_data['Degree'] = st.selectbox("Degree", options=uniques['Degree'])
            input_data['Profession'] = st.selectbox("Profession", options=uniques['Profession'])
            
        with col2:
            st.markdown("#### 📚 Academic & Work")
            input_data['CGPA'] = st.number_input("CGPA", min_value=0.0, max_value=10.0, value=7.5, step=0.1, help="Cumulative Grade Point Average (0-10)")
            input_data['Work/Study Hours'] = st.number_input("Work/Study Hours", min_value=0.0, max_value=24.0, value=6.0, help="Average daily hours")
            input_data['Academic Pressure'] = st.slider("Academic Pressure", 0.0, 5.0, 3.0, 0.5, help="Scale from 0 (Low) to 5 (High)")
            input_data['Work Pressure'] = st.slider("Work Pressure", 0.0, 5.0, 1.0, 0.5)
            input_data['Study Satisfaction'] = st.slider("Study Satisfaction", 0.0, 5.0, 3.0, 0.5)
            input_data['Job Satisfaction'] = st.slider("Job Satisfaction", 0.0, 5.0, 0.0, 0.5)
            
        with col3:
            st.markdown("#### 🧘 Lifestyle & Health")
            input_data['Sleep Duration'] = st.selectbox("Sleep Duration", options=uniques['Sleep Duration'])
            input_data['Dietary Habits'] = st.selectbox("Dietary Habits", options=uniques['Dietary Habits'])
            input_data['Financial Stress'] = st.slider("Financial Stress", 1.0, 5.0, 3.0, 0.5)
            input_data['Family History of Mental Illness'] = st.radio("Family History of Mental Illness", options=uniques['Family History of Mental Illness'], horizontal=True)
            input_data['Have you ever had suicidal thoughts ?'] = st.radio("Ever had suicidal thoughts?", options=uniques['Have you ever had suicidal thoughts ?'], horizontal=True)
            
        st.markdown("<br>", unsafe_allow_html=True)
        submit_button = st.form_submit_button(label="Run Analysis 🚀")
        
    if submit_button:
        # Convert input dictionary to dataframe
        input_df = pd.DataFrame([input_data])
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("### 📊 Analysis Results")
        
        with st.spinner("Processing data through ML pipeline..."):
            prediction = model.predict(input_df)[0]
            probability = model.predict_proba(input_df)[0]
            
            res_col1, res_col2 = st.columns([1.2, 1])
            
            with res_col1:
                if prediction == 1:
                    st.error("#### ⚠️ High Risk of Depression")
                    st.markdown(f"**Confidence Score:** `{probability[1]*100:.1f}%`")
                    st.progress(float(probability[1]))
                    st.markdown("""
                    <div style='background-color: rgba(239, 68, 68, 0.1); border-left: 4px solid #ef4444; padding: 15px; border-radius: 4px;'>
                    The model identified multiple risk factors aligning with depression indicators. Please review the recommendations carefully.
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.success("#### ✅ Low Risk of Depression")
                    st.markdown(f"**Confidence Score:** `{probability[0]*100:.1f}%`")
                    st.progress(float(probability[0]))
                    st.markdown("""
                    <div style='background-color: rgba(34, 197, 94, 0.1); border-left: 4px solid #22c55e; padding: 15px; border-radius: 4px;'>
                    The model indicates a stable profile with low alignment to depression indicators.
                    </div>
                    """, unsafe_allow_html=True)
            
            with res_col2:
                st.markdown("#### 💡 Targeted Recommendations")
                
                tips_generated = False
                if input_data['Sleep Duration'] in ['Less than 5 hours']:
                    st.warning("🌙 **Sleep Optimization:** Critical sleep deficit detected. Target 7-8 hours for cognitive recovery.")
                    tips_generated = True
                if input_data['Dietary Habits'] == 'Unhealthy':
                    st.warning("🥗 **Nutritional Focus:** Dietary habits are flagged as unhealthy. Consider nutritional counseling.")
                    tips_generated = True
                if input_data['Academic Pressure'] >= 4.0 or input_data['Work Pressure'] >= 4.0:
                    st.info("🧘 **Stress Management:** High environmental pressure detected. Implementing mindfulness or reducing workload is advised.")
                    tips_generated = True
                if input_data['Have you ever had suicidal thoughts ?'] == 'Yes':
                    st.error("🚨 **URGENT INTERVENTION:** Clinical consultation with a mental health professional is strongly recommended immediately.")
                    tips_generated = True
                
                if not tips_generated:
                    st.success("🌟 **Maintain Current Routine:** Lifestyle metrics appear balanced. Continue current healthy habits.")
                    
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Download Report feature
            report_content = f"=== MINDCARE AI PREDICTION REPORT ===\n\n"
            report_content += "STUDENT PROFILE:\n"
            for k, v in input_data.items():
                report_content += f"- {k}: {v}\n"
            report_content += "\nANALYSIS OUTCOME:\n"
            report_content += f"- Prediction: {'High Risk (Depressed)' if prediction == 1 else 'Low Risk (Not Depressed)'}\n"
            report_content += f"- Confidence Score: {max(probability)*100:.1f}%\n"
            
            buffer = io.BytesIO(report_content.encode('utf-8'))
            
            dl_col1, dl_col2, dl_col3 = st.columns([1, 2, 1])
            with dl_col2:
                st.download_button(
                    label="📥 Download Secure PDF/TXT Report",
                    data=buffer,
                    file_name="mindcare_analysis_report.txt",
                    mime="text/plain",
                    type="primary"
                )
