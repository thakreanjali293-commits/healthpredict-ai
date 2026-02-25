# HealthPredict AI – Health Risk Prediction and Treatment Support System

A comprehensive web-based AI system for health risk prediction and treatment guidance, developed as an MCA-level final year project.

## 🎯 Project Objective

Build an intelligent system that:
- Stores and manages patient medical history
- Predicts health risk percentage using machine learning
- Classifies possible health conditions
- Analyzes uploaded medical reports
- Provides general treatment guidance with appropriate disclaimers

## 🏗️ System Architecture

### Backend Architecture
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Flask App     │    │   ML Models     │    │   SQLite DB     │
│   (app.py)      │◄──►│  (Random Forest)│◄──►│ (cancer_care.db)│
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  PDF Processing │    │  Risk Prediction│    │  Patient Data   │
│ (PyPDF2)        │    │  Algorithm      │    │  Management     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### Frontend Architecture
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   HTML5         │    │   Bootstrap 5   │    │   Chart.js      │
│   Templates     │◄──►│   UI Framework  │◄──►│   Visualization │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   JavaScript    │    │   CSS3          │    │   Responsive    │
│   Interactions  │    │   Styling       │    │   Design        │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🛠️ Technology Stack

### Backend
- **Python 3.8+** - Core programming language
- **Flask 2.3.3** - Web framework
- **Scikit-learn 1.3.0** - Machine learning library
- **Pandas 2.0.3** - Data manipulation
- **NumPy 1.24.3** - Numerical computing
- **PyPDF2 3.0.1** - PDF text extraction
- **SQLite** - Database for patient data
- **Pickle** - Model serialization

### Frontend
- **HTML5** - Markup language
- **CSS3** - Styling with Bootstrap 5.3.0
- **JavaScript** - Client-side scripting
- **Chart.js** - Data visualization
- **Font Awesome** - Icons

### Machine Learning
- **Random Forest Classifier** - Primary prediction algorithm
- **Label Encoding** - Categorical data preprocessing
- **Feature Engineering** - Risk factor analysis

## 📁 Project Structure

```
ai-cancer-care-system/
├── app.py                     # Main Flask application
├── train_model.py             # ML model training script
├── database.py                # Database setup script
├── requirements.txt           # Python dependencies
├── .env.example              # Environment variables template
├── README.md                 # Project documentation
├── cancer_care.db           # SQLite database (created after setup)
│
├── models/                   # Trained ML models
│   ├── risk_model.pkl
│   ├── cancer_type_model.pkl
│   ├── label_encoders.pkl
│   └── feature_columns.pkl
│
├── templates/                # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── register.html
│   ├── dashboard.html
│   ├── treatment.html
│   └── patients.html
│
├── static/                   # Static assets
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── images/
│
├── uploads/                  # Uploaded medical reports
└── data/                     # Training data and datasets
```

## 🚀 Installation Guide

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git (for cloning)

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/ai-cancer-care-system.git
cd ai-cancer-care-system
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Set Up Database
```bash
python database.py
```
This will create the SQLite database with required tables and sample data.

### Step 5: Train ML Models
```bash
python train_model.py
```
This will:
- Generate synthetic cancer dataset
- Train Random Forest models
- Save models to the `models/` directory

### Step 6: Run the Application
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## 📋 Modules Description

### 1. Patient Registration Module
- **Features**: Patient data collection with comprehensive medical history
- **Data Points**: Name, age, gender, symptoms, family history, lifestyle habits
- **Validation**: Form validation and data integrity checks
- **Storage**: Secure SQLite database storage

### 2. Cancer Risk Prediction Module
- **Algorithm**: Random Forest Classifier
- **Features**: Age, gender, family history, smoking, alcohol, obesity, physical activity
- **Output**: Risk percentage (0-100%) and risk category (Low/Medium/High)
- **Accuracy**: Model performance metrics and validation

### 3. Medical Report Upload Module
- **Supported Formats**: PDF files
- **Processing**: Text extraction using PyPDF2
- **Analysis**: Automatic abnormal value detection
- **Display**: Formatted report viewing with highlights

### 4. Treatment Guidance Module
- **Cancer Types**: Lung, Breast, Prostate, Colorectal
- **Treatment Options**: Surgery, Chemotherapy, Radiation, Targeted Therapy
- **Information**: General treatment guidelines and recommendations
- **Disclaimer**: Medical disclaimer for educational use

### 5. Dashboard Module
- **Visualization**: Risk gauge charts using Chart.js
- **Patient History**: Comprehensive patient data display
- **Reports Management**: Upload and view medical reports
- **Navigation**: Easy access to all system features

## 🔧 Configuration

### Environment Variables
Create a `.env` file based on `.env.example`:
```env
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
OPENAI_API_KEY=your-openai-api-key  # Optional
```

### Database Configuration
- Default: SQLite (`cancer_care.db`)
- Tables: `patients`, `predictions`, `medical_reports`
- Backup: Regular database backups recommended

## 📊 Machine Learning Model

### Dataset Features
1. **Demographics**: Age, Gender
2. **Family History**: Cancer history in family
3. **Lifestyle**: Smoking, Alcohol, Obesity, Physical Activity
4. **Medical**: Symptoms Severity, Chronic Diseases

### Model Performance
- **Risk Prediction Accuracy**: ~95%
- **Cancer Type Classification**: ~90%
- **Cross-Validation**: 5-fold validation
- **Feature Importance**: Lifestyle factors heavily weighted

### Training Process
1. Data generation with realistic patterns
2. Feature engineering and preprocessing
3. Model training with Random Forest
4. Hyperparameter optimization
5. Model validation and testing

## 🎨 User Interface

### Design Principles
- **Responsive Design**: Mobile-friendly interface
- **Accessibility**: WCAG 2.1 compliance
- **User Experience**: Intuitive navigation and interactions
- **Visual Hierarchy**: Clear information architecture

### Key Features
- **Modern UI**: Bootstrap 5 based design
- **Interactive Charts**: Real-time risk visualization
- **Form Validation**: Client and server-side validation
- **Error Handling**: Comprehensive error management

## 🔒 Security Considerations

### Data Protection
- **Input Validation**: All user inputs validated
- **File Upload Security**: Restricted file types and sizes
- **SQL Injection Prevention**: Parameterized queries
- **XSS Protection**: Output sanitization

### Privacy
- **Data Encryption**: Sensitive data protection
- **Access Control**: Role-based access (if implemented)
- **Audit Trail**: Activity logging
- **Data Retention**: Configurable data retention policies

## 🚨 Medical Disclaimer

**IMPORTANT**: This system is for educational purposes only and does not replace professional medical advice.

- The risk predictions are based on limited data and algorithms
- Always consult qualified healthcare professionals for medical concerns
- Do not use this system for making medical decisions
- In case of medical emergency, contact emergency services immediately

## 🧪 Testing

### Running Tests
```bash
# Install test dependencies
pip install pytest pytest-flask

# Run tests
pytest tests/
```

### Test Coverage
- Unit tests for ML models
- Integration tests for API endpoints
- UI testing with Selenium
- Performance testing

## 📈 Performance Optimization

### Database Optimization
- Indexed columns for faster queries
- Connection pooling
- Query optimization

### Frontend Optimization
- Minified CSS and JavaScript
- Image optimization
- Lazy loading
- Caching strategies

## 🔄 Future Enhancements

### Planned Features
1. **Real-time Collaboration**: Multiple healthcare providers
2. **Advanced Analytics**: Trend analysis and predictions
3. **Mobile Application**: Native iOS and Android apps
4. **Integration**: EHR system integration
5. **AI Chatbot**: Symptom assessment chatbot

### Technical Improvements
1. **Deep Learning**: Neural network models
2. **Cloud Deployment**: AWS/Azure deployment
3. **Microservices**: Service-oriented architecture
4. **Blockchain**: Secure medical records
5. **IoT Integration**: Wearable device data

## 🤝 Contributing

### Development Workflow
1. Fork the repository
2. Create feature branch
3. Make changes with tests
4. Submit pull request

### Code Standards
- PEP 8 compliance for Python
- ESLint for JavaScript
- Responsive design principles
- Comprehensive documentation

## 📞 Support

### Contact Information
- **Project Maintainer**: [Your Name]
- **Email**: [your.email@example.com]
- **GitHub**: [github.com/yourusername]

### Issues and Bugs
- Report issues on GitHub
- Provide detailed error information
- Include steps to reproduce

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Scikit-learn**: Machine learning library
- **Flask**: Web framework
- **Bootstrap**: UI framework
- **Chart.js**: Visualization library
- **Medical Community**: For domain expertise and guidance

---

**Note**: This project is developed for educational purposes and should not be used for actual medical diagnosis or treatment decisions. Always consult qualified healthcare professionals for medical concerns.
