import pandas as pd
import numpy as np
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer

def train_and_save_model():
    print("Loading dataset...")
    df = pd.read_csv('../Student Depression Dataset.csv')
    
    # Define features and target
    target = 'Depression'
    
    # Drop 'id' column if it exists
    if 'id' in df.columns:
        df = df.drop('id', axis=1)
        
    X = df.drop(target, axis=1)
    y = df[target]
    
    # Identify numerical and categorical columns
    numerical_cols = X.select_dtypes(include=['int64', 'float64']).columns.tolist()
    categorical_cols = X.select_dtypes(include=['object', 'category']).columns.tolist()
    
    print(f"Numerical columns: {numerical_cols}")
    print(f"Categorical columns: {categorical_cols}")
    
    # Preprocessing for numerical data
    numerical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())
    ])
    
    # Preprocessing for categorical data
    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('onehot', OneHotEncoder(handle_unknown='ignore', sparse_output=False))
    ])
    
    # Bundle preprocessing for numerical and categorical data
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numerical_transformer, numerical_cols),
            ('cat', categorical_transformer, categorical_cols)
        ])
    
    # Define the model
    model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
    
    # Bundle preprocessing and modeling code in a pipeline
    clf = Pipeline(steps=[('preprocessor', preprocessor),
                          ('model', model)
                         ])
    
    print("Splitting data...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training model...")
    clf.fit(X_train, y_train)
    
    print(f"Training accuracy: {clf.score(X_train, y_train):.4f}")
    print(f"Test accuracy: {clf.score(X_test, y_test):.4f}")
    
    # Ensure models directory exists
    os.makedirs('../models', exist_ok=True)
    
    print("Saving model pipeline...")
    joblib.dump(clf, '../models/depression_model_pipeline.pkl')
    
    # Also save the columns used for training to help with the UI
    model_info = {
        'numerical_cols': numerical_cols,
        'categorical_cols': categorical_cols,
        'unique_values': {col: df[col].dropna().unique().tolist() for col in categorical_cols}
    }
    joblib.dump(model_info, '../models/model_info.pkl')
    print("Model and info saved successfully in models/")

if __name__ == "__main__":
    # Change working directory to script location
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    train_and_save_model()
