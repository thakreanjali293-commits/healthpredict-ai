"""
Machine Learning Model Training Script for Health Risk Prediction
Uses Random Forest Classifier for health risk prediction
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report
import pickle
import os

def generate_synthetic_data():
    """Generate synthetic cancer dataset for training"""
    
    np.random.seed(42)
    n_samples = 1000
    
    # Generate features
    data = {
        'age': np.random.randint(18, 80, n_samples),
        'gender': np.random.choice(['Male', 'Female'], n_samples),
        'family_history': np.random.choice(['Yes', 'No'], n_samples, p=[0.3, 0.7]),
        'smoking': np.random.choice(['Yes', 'No'], n_samples, p=[0.4, 0.6]),
        'alcohol': np.random.choice(['Yes', 'No'], n_samples, p=[0.3, 0.7]),
        'obesity': np.random.choice(['Yes', 'No'], n_samples, p=[0.35, 0.65]),
        'physical_activity': np.random.choice(['Low', 'Medium', 'High'], n_samples),
        'symptoms_severity': np.random.randint(0, 10, n_samples),
        'chronic_diseases': np.random.choice(['Yes', 'No'], n_samples, p=[0.25, 0.75])
    }
    
    df = pd.DataFrame(data)
    
    # Generate cancer risk based on features
    risk_score = np.zeros(n_samples)
    
    # Age factor
    risk_score += (df['age'] > 50) * 15
    risk_score += (df['age'] > 65) * 10
    
    # Family history
    risk_score += (df['family_history'] == 'Yes') * 20
    
    # Lifestyle factors
    risk_score += (df['smoking'] == 'Yes') * 25
    risk_score += (df['alcohol'] == 'Yes') * 10
    risk_score += (df['obesity'] == 'Yes') * 15
    risk_score += (df['physical_activity'] == 'Low') * 10
    risk_score += (df['physical_activity'] == 'Medium') * 5
    
    # Health factors
    risk_score += df['symptoms_severity'] * 3
    risk_score += (df['chronic_diseases'] == 'Yes') * 15
    
    # Add some noise
    risk_score += np.random.normal(0, 5, n_samples)
    
    # Convert to risk categories
    df['risk_percentage'] = np.clip(risk_score, 0, 100)
    
    # Create cancer type labels based on risk and other factors
    cancer_types = []
    for _, row in df.iterrows():
        if row['risk_percentage'] < 30:
            cancer_types.append('No Cancer')
        elif row['risk_percentage'] < 50:
            if row['gender'] == 'Male' and row['smoking'] == 'Yes':
                cancer_types.append('Lung Cancer')
            else:
                cancer_types.append('Low Risk')
        elif row['risk_percentage'] < 70:
            if row['gender'] == 'Female':
                cancer_types.append('Breast Cancer')
            else:
                cancer_types.append('Prostate Cancer')
        else:
            cancer_types.append(np.random.choice(['Lung Cancer', 'Breast Cancer', 'Colorectal Cancer']))
    
    df['cancer_type'] = cancer_types
    
    return df

def preprocess_data(df):
    """Preprocess data for ML training"""
    
    # Create copy
    df_processed = df.copy()
    
    # Encode categorical variables
    label_encoders = {}
    categorical_columns = ['gender', 'family_history', 'smoking', 'alcohol', 
                          'obesity', 'physical_activity', 'chronic_diseases']
    
    for col in categorical_columns:
        le = LabelEncoder()
        df_processed[col] = le.fit_transform(df_processed[col])
        label_encoders[col] = le
    
    # Features for training
    feature_columns = ['age', 'gender', 'family_history', 'smoking', 'alcohol',
                      'obesity', 'physical_activity', 'symptoms_severity', 'chronic_diseases']
    
    X = df_processed[feature_columns]
    y_risk = df_processed['risk_percentage']
    y_type = df_processed['cancer_type']
    
    return X, y_risk, y_type, label_encoders, feature_columns

def train_risk_model(X, y):
    """Train Random Forest model for risk prediction"""
    
    # Convert risk to categories for classification
    y_categories = pd.cut(y, bins=[0, 30, 70, 100], labels=['Low', 'Medium', 'High'])
    
    # Remove any NaN values
    mask = ~(y_categories.isna())
    X_clean = X[mask]
    y_clean = y_categories[mask]
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X_clean, y_clean, test_size=0.2, random_state=42)
    
    # Train Random Forest
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = rf_model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Risk Prediction Model Accuracy: {accuracy:.2f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    return rf_model

def train_cancer_type_model(X, y):
    """Train model for cancer type classification"""
    
    # Filter out 'No Cancer' and 'Low Risk' for type classification
    mask = ~y.isin(['No Cancer', 'Low Risk'])
    X_filtered = X[mask]
    y_filtered = y[mask]
    
    if len(X_filtered) == 0:
        print("No cancer cases found for type classification")
        return None
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X_filtered, y_filtered, test_size=0.2, random_state=42)
    
    # Train Random Forest
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = rf_model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Cancer Type Classification Model Accuracy: {accuracy:.2f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    return rf_model

def save_models(risk_model, type_model, label_encoders, feature_columns):
    """Save trained models and preprocessing objects"""
    
    # Create models directory if it doesn't exist
    os.makedirs('models', exist_ok=True)
    
    # Save models
    with open('models/risk_model.pkl', 'wb') as f:
        pickle.dump(risk_model, f)
    
    if type_model:
        with open('models/cancer_type_model.pkl', 'wb') as f:
            pickle.dump(type_model, f)
    
    # Save preprocessing objects
    with open('models/label_encoders.pkl', 'wb') as f:
        pickle.dump(label_encoders, f)
    
    with open('models/feature_columns.pkl', 'wb') as f:
        pickle.dump(feature_columns, f)
    
    print("Models and preprocessing objects saved successfully!")

def main():
    """Main training function"""
    
    print("Generating synthetic cancer dataset...")
    df = generate_synthetic_data()
    
    print(f"Dataset shape: {df.shape}")
    print("\nDataset preview:")
    print(df.head())
    
    print("\nRisk distribution:")
    print(df['cancer_type'].value_counts())
    
    print("\nPreprocessing data...")
    X, y_risk, y_type, label_encoders, feature_columns = preprocess_data(df)
    
    print("\nTraining risk prediction model...")
    risk_model = train_risk_model(X, y_risk)
    
    print("\nTraining cancer type classification model...")
    type_model = train_cancer_type_model(X, y_type)
    
    print("\nSaving models...")
    save_models(risk_model, type_model, label_encoders, feature_columns)
    
    print("\nTraining completed successfully!")
    print("Models saved in 'models/' directory")

if __name__ == "__main__":
    main()
