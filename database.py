"""
Database Setup Script for HealthPredict AI
Creates SQLite database with required tables for patient data
"""

import sqlite3
import os

def create_database():
    """Create SQLite database with patient table"""
    
    # Remove existing database if it exists
    if os.path.exists('health_predict.db'):
        os.remove('health_predict.db')
    
    # Create connection
    conn = sqlite3.connect('health_predict.db')
    cursor = conn.cursor()
    
    # Create patients table
    cursor.execute('''
        CREATE TABLE patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            symptoms TEXT,
            family_history TEXT,
            lifestyle_habits TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create predictions table
    cursor.execute('''
        CREATE TABLE predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            risk_percentage REAL,
            risk_category TEXT,
            predicted_cancer_type TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (patient_id) REFERENCES patients (id)
        )
    ''')
    
    # Create medical_reports table
    cursor.execute('''
        CREATE TABLE medical_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            filename TEXT,
            extracted_text TEXT,
            upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (patient_id) REFERENCES patients (id)
        )
    ''')
    
    # Insert sample data for testing
    cursor.execute('''
        INSERT INTO patients (name, age, gender, symptoms, family_history, lifestyle_habits)
        VALUES 
        ('John Doe', 45, 'Male', 'Chest pain, fatigue', 'Father had lung cancer', 'Smoker, 10 years'),
        ('Jane Smith', 38, 'Female', 'Abnormal bleeding', 'No family history', 'Non-smoker, occasional alcohol')
    ''')
    
    # Commit changes and close connection
    conn.commit()
    conn.close()
    
    print("Database 'health_predict.db' created successfully!")
    print("Tables created: patients, predictions, medical_reports")
    print("Sample data inserted for testing")

if __name__ == "__main__":
    create_database()
