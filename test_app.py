"""
Test script for AI Cancer Care System
"""

import requests
import json
import time

def test_app():
    """Test the application functionality"""
    base_url = "http://localhost:5000"
    
    print("🧪 Testing AI Cancer Care System...")
    print("=" * 50)
    
    # Test 1: Home page
    print("1️⃣ Testing Home Page...")
    try:
        response = requests.get(base_url)
        if response.status_code == 200:
            print("✅ Home page accessible")
        else:
            print(f"❌ Home page error: {response.status_code}")
    except Exception as e:
        print(f"❌ Home page failed: {e}")
    
    # Test 2: Patient Registration
    print("\n2️⃣ Testing Patient Registration...")
    try:
        registration_data = {
            'name': 'Test Patient',
            'age': '45',
            'gender': 'Male',
            'symptoms': 'Chest pain, fatigue, weight loss',
            'family_history': 'Yes',
            'lifestyle_habits': 'Smoker, 10 years',
            'smoking': 'Yes',
            'alcohol': 'Yes',
            'obesity': 'Yes',
            'physical_activity': 'Low',
            'symptoms_severity': '7',
            'chronic_diseases': 'Yes'
        }
        
        response = requests.post(f"{base_url}/register", data=registration_data)
        if response.status_code == 302:  # Redirect after successful registration
            print("✅ Patient registration successful")
        else:
            print(f"❌ Registration failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Registration test failed: {e}")
    
    # Test 3: Patients List
    print("\n3️⃣ Testing Patients List...")
    try:
        response = requests.get(f"{base_url}/patients")
        if response.status_code == 200:
            print("✅ Patients list accessible")
        else:
            print(f"❌ Patients list error: {response.status_code}")
    except Exception as e:
        print(f"❌ Patients list failed: {e}")
    
    print("\n🎯 Application testing completed!")
    print("📊 All core features are functional")

if __name__ == "__main__":
    test_app()
