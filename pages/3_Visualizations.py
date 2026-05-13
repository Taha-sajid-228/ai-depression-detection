import streamlit as st
import pandas as pd
import os
try:
    import plotly.express as px
    import plotly.graph_objects as go
    PLOTLY_AVAILABLE = True
except ImportError:
    PLOTLY_AVAILABLE = False

# Apply custom CSS
try:
    css_path = os.path.join(os.path.dirname(__file__), "..", "assets", "style.css")
    if not os.path.exists(css_path):
        css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except FileNotFoundError:
    pass

st.markdown("<h1 class='gradient-text'>📈 Advanced Visual Analytics</h1>", unsafe_allow_html=True)
st.markdown("Interactive visualizations providing granular insights into dataset features and their multi-dimensional relationships with depression.")
st.markdown("---")

if not PLOTLY_AVAILABLE:
    st.error("🚨 **Missing Dependency:** `plotly` is not installed.")
    st.info("Please install it by running: `python -m pip install plotly` or `python -m pip install -r requirements.txt`")
else:
    @st.cache_data
    def load_data():
        df = pd.read_csv('Student Depression Dataset.csv')
        # Add a text column for Depression for better plots
        df['Depression_Label'] = df['Depression'].apply(lambda x: 'High Risk (Depressed)' if x == 1 else 'Low Risk (Not Depressed)')
        return df

    try:
        df = load_data()
        
        # Set default plotly template for dark mode
        px.defaults.template = "plotly_dark"
        
        tab1, tab2, tab3 = st.tabs(["📊 Distribution Analytics", "🎓 Academic Factors", "🔗 Correlation Matrix"])
        
        with tab1:
            st.markdown("### Demographic & General Distributions")
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Overall Depression Rate")
                st.markdown("<p style='color:#94a3b8; font-size: 0.9rem;'>Shows the base proportion of depressed vs non-depressed students.</p>", unsafe_allow_html=True)
                fig1 = px.pie(df, names='Depression_Label', hole=0.4,
                              color='Depression_Label', color_discrete_map={'High Risk (Depressed)':'#ef4444', 'Low Risk (Not Depressed)':'#22c55e'})
                fig1.update_layout(margin=dict(t=20, b=20, l=20, r=20), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
                st.plotly_chart(fig1, use_container_width=True)
                
            with col2:
                st.markdown("#### Gender Impact on Depression")
                st.markdown("<p style='color:#94a3b8; font-size: 0.9rem;'>Distribution of depression cases segmented by gender identity.</p>", unsafe_allow_html=True)
                fig2 = px.histogram(df, x='Gender', color='Depression_Label', barmode='group',
                                    color_discrete_map={'High Risk (Depressed)':'#ef4444', 'Low Risk (Not Depressed)':'#22c55e'})
                fig2.update_layout(margin=dict(t=20, b=20, l=20, r=20), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', yaxis_title="Number of Students")
                st.plotly_chart(fig2, use_container_width=True)

        with tab2:
            st.markdown("### Environmental Stressors")
            col3, col4 = st.columns(2)
            
            with col3:
                st.markdown("#### Academic Pressure Distributions")
                st.markdown("<p style='color:#94a3b8; font-size: 0.9rem;'>Statistical dispersion of academic pressure between risk groups.</p>", unsafe_allow_html=True)
                fig3 = px.box(df, x='Depression_Label', y='Academic Pressure', color='Depression_Label',
                              color_discrete_map={'High Risk (Depressed)':'#ef4444', 'Low Risk (Not Depressed)':'#22c55e'})
                fig3.update_layout(margin=dict(t=20, b=20, l=20, r=20), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
                st.plotly_chart(fig3, use_container_width=True)
                
            with col4:
                st.markdown("#### Sleep Duration Impact")
                st.markdown("<p style='color:#94a3b8; font-size: 0.9rem;'>Correlation between hours of sleep and incidence of depression.</p>", unsafe_allow_html=True)
                fig4 = px.histogram(df, x='Sleep Duration', color='Depression_Label', barmode='group',
                                    color_discrete_map={'High Risk (Depressed)':'#ef4444', 'Low Risk (Not Depressed)':'#22c55e'},
                                    category_orders={"Sleep Duration": ["Less than 5 hours", "5-6 hours", "7-8 hours", "More than 8 hours"]})
                fig4.update_layout(margin=dict(t=20, b=20, l=20, r=20), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
                st.plotly_chart(fig4, use_container_width=True)

        with tab3:
            st.markdown("### Feature Correlation Heatmap")
            st.markdown("<p style='color:#94a3b8; font-size: 0.9rem;'>Understand linear relationships across all continuous numerical variables in the dataset.</p>", unsafe_allow_html=True)
            
            num_df = df.select_dtypes(include=['int64', 'float64']).drop('id', axis=1, errors='ignore')
            corr = num_df.corr()
            
            fig5 = px.imshow(corr, text_auto='.2f', aspect="auto", color_continuous_scale='Purpor')
            fig5.update_layout(margin=dict(t=20, b=20, l=20, r=20), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig5, use_container_width=True)

    except FileNotFoundError:
        st.error("🚨 Dataset file 'Student Depression Dataset.csv' not found. Cannot load visualizations.")
