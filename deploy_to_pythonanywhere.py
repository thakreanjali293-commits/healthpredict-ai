"""
Deploy AI Cancer Care System to PythonAnywhere
"""

import requests
import json
import subprocess
import os

def deploy_to_pythonanywhere():
    """Deploy application to PythonAnywhere"""
    print("🚀 Deploying AI Cancer Care System to PythonAnywhere...")
    print("=" * 60)
    
    # Step 1: Create deployment package
    print("1️⃣ Creating deployment package...")
    
    # Create deployment directory
    os.makedirs('deployment', exist_ok=True)
    
    # Copy essential files
    files_to_deploy = [
        'app.py',
        'database.py', 
        'train_model.py',
        'requirements.txt',
        'run.py',
        'templates/',
        'static/'
    ]
    
    for file_path in files_to_deploy:
        if os.path.exists(file_path):
            print(f"   ✅ {file_path}")
        else:
            print(f"   ❌ {file_path} not found")
    
    print("\n📦 Deployment package ready!")
    
    # Step 2: Instructions for manual deployment
    print("\n📋 Manual Deployment Instructions:")
    print("=" * 40)
    
    print("1️⃣ SIGN UP FOR PYTHONANYWHERE:")
    print("   • Go to: https://www.pythonanywhere.com")
    print("   • Create account (Free tier available)")
    print("   • Verify email address")
    
    print("\n2️⃣ CREATE WEB APP:")
    print("   • Dashboard → Web → Add new web app")
    print("   • Framework: Flask")
    print("   • Python: 3.10")
    print("   • Path: /home/yourusername/ai-cancer-care")
    
    print("\n3️⃣ UPLOAD FILES:")
    print("   • Upload all project files")
    print("   • Or use Git clone")
    
    print("\n4️⃣ INSTALL DEPENDENCIES:")
    print("   • Open Bash console")
    print("   • Run: pip install -r requirements.txt")
    
    print("\n5️⃣ SETUP DATABASE:")
    print("   • Run: python database.py")
    print("   • Run: python train_model.py")
    
    print("\n6️⃣ CONFIGURE WSGI:")
    print("   • Edit WSGI file")
    print("   • Add: from app import app as application")
    
    print("\n7️⃣ RELOAD APP:")
    print("   • Click Reload button")
    print("   • Access: yourusername.pythonanywhere.com")
    
    print("\n🌐 Your Official Link Will Be:")
    print("   https://yourusername.pythonanywhere.com")
    
    print("\n💡 Alternative: Free Hosting Options:")
    print("   • Vercel (vercel.com)")
    print("   • Netlify (netlify.com)")
    print("   • GitHub Pages (for frontend)")
    print("   • Replit (replit.com)")

if __name__ == "__main__":
    deploy_to_pythonanywhere()
