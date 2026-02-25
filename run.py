"""
HealthPredict AI - Application Runner
Convenient script to set up and run the complete application
"""

import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version}")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def setup_database():
    """Set up the database"""
    print("🗄️ Setting up database...")
    try:
        subprocess.check_call([sys.executable, "database.py"])
        print("✅ Database setup completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Database setup failed: {e}")
        return False

def train_models():
    """Train ML models"""
    print("🤖 Training ML models...")
    try:
        subprocess.check_call([sys.executable, "train_model.py"])
        print("✅ Model training completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Model training failed: {e}")
        return False

def check_files():
    """Check if required files exist"""
    required_files = [
        'app.py',
        'database.py',
        'train_model.py',
        'requirements.txt',
        'templates/base.html',
        'static/css/style.css',
        'static/js/script.js'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ Missing required files:")
        for file in missing_files:
            print(f"   - {file}")
        return False
    
    print("✅ All required files present")
    return True

def create_directories():
    """Create necessary directories"""
    directories = ['uploads', 'models', 'logs', 'data']
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"📁 Created directory: {directory}")

def run_application():
    """Run the Flask application"""
    print("🚀 Starting AI Cancer Care System...")
    print("📍 Application will be available at: http://localhost:5000")
    print("🔄 Press Ctrl+C to stop the server")
    print("-" * 50)
    
    # Open browser after a short delay
    def open_browser():
        time.sleep(2)
        webbrowser.open('http://localhost:5000')
    
    import threading
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    try:
        subprocess.run([sys.executable, "app.py"], check=True)
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"❌ Application failed to start: {e}")

def main():
    """Main setup and run function"""
    print("🏥 HealthPredict AI - Setup & Run")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Check required files
    if not check_files():
        return
    
    # Create directories
    create_directories()
    
    # Ask user what to do
    print("\n🎯 What would you like to do?")
    print("1. Full setup (install dependencies + database + models)")
    print("2. Install dependencies only")
    print("3. Setup database only")
    print("4. Train models only")
    print("5. Run application (assumes everything is set up)")
    print("6. Exit")
    
    choice = input("\nEnter your choice (1-6): ").strip()
    
    if choice == "1":
        # Full setup
        if not install_dependencies():
            return
        if not setup_database():
            return
        if not train_models():
            return
        run_application()
        
    elif choice == "2":
        install_dependencies()
        
    elif choice == "3":
        setup_database()
        
    elif choice == "4":
        train_models()
        
    elif choice == "5":
        run_application()
        
    elif choice == "6":
        print("👋 Goodbye!")
        
    else:
        print("❌ Invalid choice. Please run the script again.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 Setup interrupted by user")
    except Exception as e:
        print(f"❌ An error occurred: {e}")
        sys.exit(1)
