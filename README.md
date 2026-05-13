# MindCare - Student Depression Prediction System

Welcome to MindCare, a professional AI healthcare dashboard for predicting student depression based on academic and lifestyle factors.

## 🌟 Features
- **Multipage Architecture**: Clean and modular Streamlit UI with sidebar navigation.
- **Data Analysis**: View dataset properties and descriptive statistics.
- **Depression Prediction**: Fill out a student profile to get an instant prediction and confidence level. Download the analysis report.
- **Interactive Visualizations**: Dynamic charts using Plotly.
- **Modern UI**: Custom CSS styling, responsive cards, and clean typography.

## 📁 Project Structure
```
├── app.py                            # Main application entry point (Home)
├── pages/
│   ├── 1_Data_Analysis.py            # Dataset overview
│   ├── 2_Depression_Prediction.py    # ML prediction page
│   ├── 3_Visualizations.py           # Plotly interactive graphs
│   └── 4_About_Project.py            # Credits and awareness info
├── models/
│   ├── depression_model_pipeline.pkl # Trained Random Forest model + Preprocessor
│   └── model_info.pkl                # Metadata (columns and unique values)
├── scripts/
│   └── train_model.py                # Script to train and save the ML model
├── assets/
│   └── style.css                     # Custom CSS for the dashboard
├── Student Depression Dataset.csv    # Original dataset
└── requirements.txt                  # Python dependencies
```

## 🚀 How to Run Locally

1. **Install Dependencies**
   Make sure you have Python installed. If `pip` is not recognized, ensure your Python installation includes pip and it is added to your PATH.
   ```bash
   python -m pip install -r requirements.txt
   ```
   *(Note: Ensure `plotly` installs successfully for the Visualizations page to work!)*

2. **Run the Application**
   Start the Streamlit server:
   ```bash
   streamlit run app.py
   ```

3. **Access the Dashboard**
   Open your browser and navigate to `http://localhost:8501`.

## 🤖 Retraining the Model (Optional)
If you want to retrain the model on updated data:
```bash
python scripts/train_model.py
```
This will generate new `.pkl` files in the `models/` directory.

## 👥 Team Credits
- 24F-0603
- 24F-0760
- 24F-0798
