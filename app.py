"""
HealthPredict AI - Risk Prediction and Treatment Support System
Main Flask Application
"""

import os
import sqlite3
import pickle
import numpy as np
import pandas as pd
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from werkzeug.utils import secure_filename
import PyPDF2
from io import BytesIO
import re

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load ML models and preprocessing objects
def load_models():
    """Load trained ML models"""
    try:
        with open('models/risk_model.pkl', 'rb') as f:
            risk_model = pickle.load(f)
        
        with open('models/cancer_type_model.pkl', 'rb') as f:
            cancer_type_model = pickle.load(f)
        
        with open('models/label_encoders.pkl', 'rb') as f:
            label_encoders = pickle.load(f)
        
        with open('models/feature_columns.pkl', 'rb') as f:
            feature_columns = pickle.load(f)
        
        return risk_model, cancer_type_model, label_encoders, feature_columns
    except FileNotFoundError:
        print("Models not found. Please run train_model.py first.")
        return None, None, None, None

# Load models at startup
risk_model, cancer_type_model, label_encoders, feature_columns = load_models()

def allowed_file(filename):
    """Check if file has allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect('health_predict.db', detect_types=sqlite3.PARSE_DECLTYPES | sqlite3.PARSE_COLNAMES)
    conn.row_factory = sqlite3.Row
    return conn

def extract_text_from_pdf(pdf_file):
    """Extract text from uploaded PDF file"""
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    except Exception as e:
        print(f"Error extracting PDF: {e}")
        return None

def highlight_abnormal_values(text):
    """Highlight potentially abnormal medical values in text"""
    abnormal_patterns = [
        (r'(?i)(glucose|blood sugar).*?(\d+\.?\d*)\s*(mg/dl|mmol/l)', 
         lambda m: f"**{m.group(1)}: {m.group(2)} {m.group(3)}**" if float(m.group(2)) > 126 else m.group(0)),
        (r'(?i)(blood pressure).*?(\d+)/(\d+)\s*(mmhg)', 
         lambda m: f"**{m.group(1)}: {m.group(2)}/{m.group(3)} {m.group(4)}**" if int(m.group(2)) > 140 or int(m.group(3)) > 90 else m.group(0)),
        (r'(?i)(hemoglobin|hgb).*?(\d+\.?\d*)\s*(g/dl)', 
         lambda m: f"**{m.group(1)}: {m.group(2)} {m.group(3)}**" if float(m.group(2)) < 12 or float(m.group(2)) > 16 else m.group(0)),
        (r'(?i)(white blood cells|wbc).*?(\d+\.?\d*)\s*(k/μl|cells/μl)', 
         lambda m: f"**{m.group(1)}: {m.group(2)} {m.group(3)}**" if float(m.group(2)) > 11 or float(m.group(2)) < 4 else m.group(0)),
    ]
    
    highlighted_text = text
    for pattern, highlight_func in abnormal_patterns:
        highlighted_text = re.sub(pattern, highlight_func, highlighted_text)
    
    return highlighted_text

def predict_cancer_risk(patient_data):
    """Predict cancer risk using trained ML model"""
    if not risk_model:
        return None, None, None
    
    try:
        # Prepare input data
        input_data = {}
        
        # Map form data to model features
        input_data['age'] = int(patient_data['age'])
        input_data['gender'] = label_encoders['gender'].transform([patient_data['gender']])[0]
        input_data['family_history'] = label_encoders['family_history'].transform([patient_data['family_history']])[0]
        input_data['smoking'] = label_encoders['smoking'].transform([patient_data['smoking']])[0]
        input_data['alcohol'] = label_encoders['alcohol'].transform([patient_data['alcohol']])[0]
        input_data['obesity'] = label_encoders['obesity'].transform([patient_data['obesity']])[0]
        input_data['physical_activity'] = label_encoders['physical_activity'].transform([patient_data['physical_activity']])[0]
        input_data['symptoms_severity'] = int(patient_data['symptoms_severity'])
        input_data['chronic_diseases'] = label_encoders['chronic_diseases'].transform([patient_data['chronic_diseases']])[0]
        
        # Create DataFrame in correct order
        input_df = pd.DataFrame([input_data], columns=feature_columns)
        
        # Predict risk category
        risk_category = risk_model.predict(input_df)[0]
        
        # Get prediction probabilities
        risk_probabilities = risk_model.predict_proba(input_df)[0]
        class_names = risk_model.classes_
        
        # Calculate risk percentage
        if 'High' in class_names:
            high_risk_idx = np.where(class_names == 'High')[0][0]
            risk_percentage = risk_probabilities[high_risk_idx] * 100
        else:
            risk_percentage = 30  # Default medium risk
        
        # Predict cancer type if risk is high
        cancer_type = None
        if risk_category == 'High' and cancer_type_model:
            cancer_type = cancer_type_model.predict(input_df)[0]
        
        return risk_percentage, risk_category, cancer_type
        
    except Exception as e:
        print(f"Prediction error: {e}")
        return None, None, None

def get_treatment_guidance(cancer_type):
    """Get general treatment guidance based on cancer type"""
    treatments = {
        'Lung Cancer': {
            'surgery': 'Lobectomy or pneumonectomy may be recommended for early-stage lung cancer',
            'chemotherapy': 'Combination chemotherapy with drugs like cisplatin, carboplatin',
            'radiation': 'External beam radiation therapy or stereotactic body radiotherapy',
            'targeted_therapy': 'EGFR inhibitors, ALK inhibitors for specific mutations'
        },
        'Breast Cancer': {
            'surgery': 'Lumpectomy or mastectomy depending on tumor size and stage',
            'chemotherapy': 'Anthracyclines, taxanes, or combination regimens',
            'radiation': 'Whole-breast radiation after lumpectomy',
            'hormone_therapy': 'Tamoxifen, aromatase inhibitors for hormone receptor-positive cancers'
        },
        'Prostate Cancer': {
            'surgery': 'Radical prostatectomy for localized cancer',
            'chemotherapy': 'Docetaxel for advanced prostate cancer',
            'radiation': 'External beam radiation or brachytherapy',
            'hormone_therapy': 'Androgen deprivation therapy (ADT)'
        },
        'Colorectal Cancer': {
            'surgery': 'Colectomy or rectal resection depending on location',
            'chemotherapy': 'FOLFOX, FOLFIRI regimens',
            'radiation': 'Neoadjuvant or adjuvant radiation for rectal cancer',
            'targeted_therapy': 'Bevacizumab, cetuximab for specific cases'
        }
    }
    
    return treatments.get(cancer_type, {
        'surgery': 'Surgical intervention may be considered based on tumor characteristics',
        'chemotherapy': 'Chemotherapy regimen will be determined by oncologist',
        'radiation': 'Radiation therapy may be recommended based on cancer stage',
        'note': 'Specific treatment plan should be discussed with healthcare provider'
    })

# Routes
@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Patient registration"""
    if request.method == 'POST':
        # Get form data
        patient_data = {
            'name': request.form['name'],
            'age': request.form['age'],
            'gender': request.form['gender'],
            'symptoms': request.form['symptoms'],
            'family_history': request.form['family_history'],
            'lifestyle_habits': request.form['lifestyle_habits'],
            'smoking': request.form.get('smoking', 'No'),
            'alcohol': request.form.get('alcohol', 'No'),
            'obesity': request.form.get('obesity', 'No'),
            'physical_activity': request.form.get('physical_activity', 'Medium'),
            'symptoms_severity': request.form.get('symptoms_severity', '5'),
            'chronic_diseases': request.form.get('chronic_diseases', 'No')
        }
        
        # Save to database
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO patients (name, age, gender, symptoms, family_history, lifestyle_habits)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (patient_data['name'], patient_data['age'], patient_data['gender'],
              patient_data['symptoms'], patient_data['family_history'], patient_data['lifestyle_habits']))
        patient_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        # Predict cancer risk
        risk_percentage, risk_category, cancer_type = predict_cancer_risk(patient_data)
        
        if risk_percentage is not None:
            # Save prediction to database
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO predictions (patient_id, risk_percentage, risk_category, predicted_cancer_type)
                VALUES (?, ?, ?, ?)
            ''', (patient_id, risk_percentage, risk_category, cancer_type))
            conn.commit()
            conn.close()
            
            flash(f'Patient registered successfully! Risk assessment completed.', 'success')
            return redirect(url_for('dashboard', patient_id=patient_id))
        else:
            flash('Patient registered but risk prediction failed. Models may not be trained.', 'warning')
            return redirect(url_for('dashboard', patient_id=patient_id))
    
    return render_template('register.html')

@app.route('/dashboard/<int:patient_id>')
def dashboard(patient_id):
    """Patient dashboard"""
    conn = get_db_connection()
    
    # Get patient data
    patient = conn.execute('SELECT * FROM patients WHERE id = ?', (patient_id,)).fetchone()
    
    if not patient:
        flash('Patient not found.', 'error')
        return redirect(url_for('index'))
    
    # Get latest prediction
    prediction = conn.execute('''
        SELECT * FROM predictions 
        WHERE patient_id = ? 
        ORDER BY created_at DESC 
        LIMIT 1
    ''', (patient_id,)).fetchone()
    
    # Get medical reports
    reports = conn.execute('''
        SELECT * FROM medical_reports 
        WHERE patient_id = ? 
        ORDER BY upload_date DESC
    ''', (patient_id,)).fetchall()
    
    conn.close()
    
    return render_template('dashboard.html', patient=patient, prediction=prediction, reports=reports)

@app.route('/upload_report', methods=['POST'])
def upload_report():
    """Upload and process medical report"""
    if 'file' not in request.files:
        flash('No file selected.', 'error')
        return redirect(request.referrer)
    
    file = request.files['file']
    patient_id = request.form.get('patient_id')
    
    if file.filename == '':
        flash('No file selected.', 'error')
        return redirect(request.referrer)
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        
        # Extract text from PDF
        pdf_text = extract_text_from_pdf(file)
        
        if pdf_text:
            # Highlight abnormal values
            highlighted_text = highlight_abnormal_values(pdf_text)
            
            # Save to database
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO medical_reports (patient_id, filename, extracted_text)
                VALUES (?, ?, ?)
            ''', (patient_id, filename, highlighted_text))
            conn.commit()
            conn.close()
            
            flash('Medical report uploaded and processed successfully!', 'success')
        else:
            flash('Error processing PDF file.', 'error')
    else:
        flash('Invalid file type. Please upload PDF files only.', 'error')
    
    return redirect(url_for('dashboard', patient_id=patient_id))

@app.route('/treatment_guidance/<int:patient_id>')
def treatment_guidance(patient_id):
    """Show treatment guidance"""
    conn = get_db_connection()
    
    # Get patient and prediction data
    patient = conn.execute('SELECT * FROM patients WHERE id = ?', (patient_id,)).fetchone()
    prediction = conn.execute('''
        SELECT * FROM predictions 
        WHERE patient_id = ? 
        ORDER BY created_at DESC 
        LIMIT 1
    ''', (patient_id,)).fetchone()
    
    conn.close()
    
    if not patient or not prediction:
        flash('Patient or prediction data not found.', 'error')
        return redirect(url_for('index'))
    
    # Get treatment guidance
    cancer_type = prediction['predicted_cancer_type']
    treatments = get_treatment_guidance(cancer_type) if cancer_type else {}
    
    return render_template('treatment.html', patient=patient, prediction=prediction, treatments=treatments)

@app.route('/patients')
def patients_list():
    """List all patients"""
    conn = get_db_connection()
    patients = conn.execute('''
        SELECT p.*, pr.risk_percentage, pr.risk_category, pr.created_at as prediction_date
        FROM patients p
        LEFT JOIN predictions pr ON p.id = pr.patient_id
        LEFT JOIN (
            SELECT patient_id, MAX(created_at) as max_date
            FROM predictions
            GROUP BY patient_id
        ) latest ON pr.patient_id = latest.patient_id AND pr.created_at = latest.max_date
        ORDER BY p.id DESC
    ''').fetchall()
    conn.close()
    
    return render_template('patients.html', patients=patients)

if __name__ == '__main__':
    app.run(debug=True)
