# AI Cancer Care System - Deployment Guide

This guide will help you deploy the AI Cancer Care System to various platforms.

## 🚀 Quick Deployment Options

### Option 1: PythonAnywhere (Recommended for Beginners)
### Option 2: Heroku (Free Tier Available)
### Option 3: Vercel (Static Frontend + API)
### Option 4: AWS EC2 (Professional)
### Option 5: DigitalOcean (Budget-Friendly)
### Option 6: Self-Hosted (VPS/Dedicated Server)

---

## 🌐 Option 1: PythonAnywhere Deployment

### Prerequisites
- PythonAnywhere account (free tier available)
- Git repository of your project

### Step 1: Setup PythonAnywhere Account
1. Sign up at [pythonanywhere.com](https://www.pythonanywhere.com)
2. Choose "Beginner" or "Custom" account
3. Go to Dashboard → Web → Add a new web app

### Step 2: Configure Web App
1. Select "Flask" framework
2. Choose Python 3.10 or higher
3. Set project path: `/home/yourusername/ai-cancer-care`

### Step 3: Upload Project Files
```bash
# Method 1: Git Clone
git clone https://github.com/yourusername/ai-cancer-care-system.git

# Method 2: Manual Upload
# Upload all project files via PythonAnywhere file manager
```

### Step 4: Install Dependencies
```bash
# In PythonAnywhere Bash console
cd ai-cancer-care
pip install -r requirements.txt
```

### Step 5: Setup Database
```bash
python database.py
python train_model.py
```

### Step 6: Configure WSGI
Edit your WSGI file (`/var/www/yourusername_pythonanywhere_com_wsgi.py`):
```python
import sys
import os

# Add your project directory to the path
project_home = '/home/yourusername/ai-cancer-care'
if project_home not in sys.path:
    sys.path = [project_home] + sys.path

# Import flask app
from app import app as application
```

### Step 7: Reload Web App
1. Go to Web tab
2. Click "Reload" button
3. Your app will be available at `yourusername.pythonanywhere.com`

---

## ⚡ Option 2: Heroku Deployment

### Prerequisites
- Heroku account (free tier available)
- Heroku CLI installed
- Git repository

### Step 1: Prepare Project for Heroku
Create `Procfile` in project root:
```
web: gunicorn app:app
```

Create `runtime.txt`:
```
python-3.10.7
```

Update `requirements.txt` to include gunicorn:
```
Flask==2.3.3
gunicorn==20.1.0
Flask-SQLAlchemy==3.0.5
Werkzeug==2.3.7
scikit-learn==1.3.0
pandas==2.0.3
numpy==1.24.3
PyPDF2==3.0.1
python-dotenv==1.0.0
openai==0.28.1
matplotlib==3.7.2
seaborn==0.12.2
plotly==5.15.0
Pillow==10.0.0
requests==2.31.0
```

### Step 2: Initialize Git and Deploy
```bash
git init
git add .
git commit -m "Initial deployment"
heroku create your-app-name
git push heroku master
```

### Step 3: Setup Database on Heroku
```bash
heroku run python database.py
heroku run python train_model.py
```

### Step 4: Scale Dynos
```bash
heroku ps:scale web=1
```

Your app will be available at `your-app-name.herokuapp.com`

---

## 🎨 Option 3: Vercel Deployment (Frontend + API)

### Step 1: Separate Frontend and Backend
Create two folders:
```
ai-cancer-care/
├── frontend/     # React/Vue/Static HTML
├── backend/      # Flask API
└── api/          # API endpoints
```

### Step 2: Deploy Backend to Vercel
1. Create `vercel.json`:
```json
{
  "version": 2,
  "builds": [
    {
      "src": "app.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "app.py"
    }
  ]
}
```

2. Deploy:
```bash
vercel --prod
```

### Step 3: Deploy Frontend
```bash
cd frontend
vercel --prod
```

---

## ☁️ Option 4: AWS EC2 Deployment

### Prerequisites
- AWS account
- EC2 instance (t2.micro for free tier)
- Domain name (optional)

### Step 1: Launch EC2 Instance
1. Go to AWS Console → EC2 → Launch Instance
2. Choose Amazon Linux 2 AMI
3. Select t2.micro (Free Tier)
4. Configure security groups (allow HTTP 80, HTTPS 443)

### Step 2: Connect to Instance
```bash
ssh -i your-key.pem ec2-user@your-ec2-ip
```

### Step 3: Setup Environment
```bash
# Update system
sudo yum update -y

# Install Python 3.10
sudo yum install python3 python3-pip git -y

# Clone project
git clone https://github.com/yourusername/ai-cancer-care-system.git
cd ai-cancer-care-system

# Install dependencies
pip3 install -r requirements.txt

# Setup database
python3 database.py
python3 train_model.py
```

### Step 4: Install Gunicorn
```bash
pip3 install gunicorn
```

### Step 5: Create Systemd Service
Create `/etc/systemd/system/ai-cancer-care.service`:
```ini
[Unit]
Description=AI Cancer Care System
After=network.target

[Service]
User=ec2-user
Group=ec2-user
WorkingDirectory=/home/ec2-user/ai-cancer-care-system
ExecStart=/usr/local/bin/gunicorn --workers 3 --bind unix:ai-cancer-care.sock -m 007 app:app

[Install]
WantedBy=multi-user.target
```

### Step 6: Configure Nginx
Create `/etc/nginx/conf.d/ai-cancer-care.conf`:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        include proxy_params;
        proxy_pass http://unix:/home/ec2-user/ai-cancer-care-system/ai-cancer-care.sock;
    }
}
```

### Step 7: Start Services
```bash
sudo systemctl start ai-cancer-care
sudo systemctl enable ai-cancer-care
sudo systemctl start nginx
sudo systemctl enable nginx
```

---

## 🌊 Option 5: DigitalOcean Deployment

### Step 1: Create Droplet
1. Sign up at [digitalocean.com](https://www.digitalocean.com)
2. Create Droplet (Ubuntu 22.04, $5/month)
3. Choose region and size

### Step 2: Setup Server
```bash
# Connect to droplet
ssh root@your-droplet-ip

# Update system
apt update && apt upgrade -y

# Install Python and dependencies
apt install python3 python3-pip python3-venv git nginx -y

# Create user
adduser deployer
usermod -aG sudo deployer
su - deployer
```

### Step 3: Deploy Application
```bash
# Clone project
git clone https://github.com/yourusername/ai-cancer-care-system.git
cd ai-cancer-care-system

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Setup database
python database.py
python train_model.py

# Install gunicorn
pip install gunicorn
```

### Step 4: Configure Services
Follow similar steps as AWS EC2 for systemd and nginx configuration.

---

## 🏠 Option 6: Self-Hosted VPS Deployment

### Prerequisites
- VPS or dedicated server
- Ubuntu/CentOS/Debian OS
- SSH access

### Step 1: Server Setup
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install required packages
sudo apt install python3 python3-pip python3-venv git nginx supervisor -y

# Create deployment user
sudo adduser deployer
sudo usermod -aG sudo deployer
```

### Step 2: Application Deployment
```bash
# Switch to deployer
su - deployer

# Clone project
git clone https://github.com/yourusername/ai-cancer-care-system.git
cd ai-cancer-care-system

# Setup virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Setup database and models
python database.py
python train_model.py
```

### Step 3: Process Management
Create supervisor config `/etc/supervisor/conf.d/ai-cancer-care.conf`:
```ini
[program:ai-cancer-care]
command=/home/deployer/ai-cancer-care-system/venv/bin/gunicorn app:app
directory=/home/deployer/ai-cancer-care-system
user=deployer
autostart=true
autorestart=true
redirect_stderr=true
```

### Step 4: Web Server Configuration
Configure nginx to proxy requests to gunicorn.

---

## 🔧 Production Configuration

### Environment Variables
Create `.env` file for production:
```env
FLASK_ENV=production
SECRET_KEY=your-very-secure-secret-key
DATABASE_URL=sqlite:///production_cancer_care.db
MAX_CONTENT_LENGTH=16777216
```

### Security Settings
```python
# In app.py, add for production
from flask_talisman import Talisman
Talisman(app, force_https=True)
```

### Database Backup
```bash
# Create backup script
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
sqlite3 cancer_care.db ".backup backup_$DATE.db"
```

### SSL Certificate
```bash
# Let's Encrypt for free SSL
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d yourdomain.com
```

---

## 📊 Monitoring and Maintenance

### Application Monitoring
1. **Uptime monitoring**: UptimeRobot
2. **Error tracking**: Sentry
3. **Performance**: New Relic or DataDog

### Backup Strategy
1. **Database**: Daily automated backups
2. **Code**: Git version control
3. **Files**: Cloud storage backup

### Scaling Considerations
1. **Load Balancer**: Multiple app instances
2. **CDN**: CloudFlare for static assets
3. **Database**: PostgreSQL for production

---

## 🚨 Important Notes

### Security
- Change default secret keys
- Use HTTPS in production
- Implement user authentication
- Regular security updates

### Performance
- Use production WSGI server (Gunicorn/uWSGI)
- Enable gzip compression
- Optimize database queries
- Cache static assets

### Legal Compliance
- Add privacy policy
- Terms of service
- HIPAA compliance for medical data
- GDPR compliance if serving EU users

---

## 🆘 Troubleshooting

### Common Issues
1. **Import errors**: Check Python version and dependencies
2. **Database errors**: Verify file permissions
3. **Static files**: Configure web server properly
4. **Memory issues**: Upgrade server RAM or optimize code

### Debug Mode
```python
# Disable debug in production
app.run(debug=False)
```

### Log Files
```bash
# Check application logs
tail -f /var/log/nginx/error.log
tail -f /var/log/supervisor/ai-cancer-care.log
```

---

## 📞 Support

For deployment issues:
1. Check platform-specific documentation
2. Review error logs
3. Test in development first
4. Use community forums

Choose the deployment option that best fits your budget and technical expertise!
