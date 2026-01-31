# Deployment Guide - Event Planning Simulator

Panduan lengkap untuk deploy Event Planning Simulator ke production.

---

## 📋 Table of Contents

1. [Local Development](#local-development)
2. [Streamlit Cloud](#streamlit-cloud)
3. [Heroku](#heroku)
4. [Docker](#docker)
5. [AWS](#aws)
6. [Custom Server](#custom-server)

---

## 🖥 Local Development

### Setup

```bash
# Clone repository
git clone <repository-url>
cd event-planning-simulator

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py
```

**Access:** http://localhost:8501

---

## ☁️ Streamlit Cloud

Cara tercepat dan gratis untuk deploy.

### Steps:

1. **Push ke GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-github-repo>
   git push -u origin main
   ```

2. **Deploy di Streamlit Cloud**
   - Kunjungi https://share.streamlit.io
   - Login dengan GitHub
   - Click "New app"
   - Select repository: `event-planning-simulator`
   - Main file path: `app.py`
   - Click "Deploy"

3. **Configuration**
   - Advanced settings > Python version: 3.10
   - Secrets (jika diperlukan):
     ```toml
     [auth]
     admin_email = "aryhharyanto@proton.me"
     admin_password = "secure_password_here"
     verification_code = "PREMIUM2026"
     ```

**URL:** https://your-app-name.streamlit.app

---

## 🚀 Heroku

### Prerequisites:
- Heroku account
- Heroku CLI installed

### Steps:

1. **Create Procfile**
   ```bash
   echo "web: sh setup.sh && streamlit run app.py" > Procfile
   ```

2. **Create setup.sh**
   ```bash
   cat > setup.sh << EOF
   mkdir -p ~/.streamlit/
   echo "\
   [server]\n\
   headless = true\n\
   port = \$PORT\n\
   enableCORS = false\n\
   \n\
   " > ~/.streamlit/config.toml
   EOF
   ```

3. **Deploy**
   ```bash
   heroku login
   heroku create event-planning-simulator
   git push heroku main
   ```

4. **Set Config Vars**
   ```bash
   heroku config:set VERIFICATION_CODE=PREMIUM2026
   ```

**URL:** https://event-planning-simulator.herokuapp.com

---

## 🐳 Docker

### Dockerfile

```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 8501

# Run application
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8501:8501"
    environment:
      - VERIFICATION_CODE=PREMIUM2026
    volumes:
      - ./data:/app/data
    restart: unless-stopped
```

### Commands:

```bash
# Build image
docker build -t event-planning-simulator .

# Run container
docker run -p 8501:8501 event-planning-simulator

# Or use docker-compose
docker-compose up -d
```

**Access:** http://localhost:8501

---

## ☁️ AWS

### Option 1: EC2

1. **Launch EC2 Instance**
   - AMI: Ubuntu 22.04
   - Instance type: t2.micro (free tier)
   - Security group: Allow port 8501

2. **Setup**
   ```bash
   # SSH to instance
   ssh -i your-key.pem ubuntu@ec2-ip-address

   # Install dependencies
   sudo apt update
   sudo apt install python3-pip python3-venv -y

   # Clone repository
   git clone <repository-url>
   cd event-planning-simulator

   # Install requirements
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt

   # Run with screen (persistent)
   screen -S streamlit
   streamlit run app.py --server.port=8501 --server.address=0.0.0.0
   # Press Ctrl+A then D to detach
   ```

3. **Setup Nginx (Optional)**
   ```bash
   sudo apt install nginx -y
   
   # Configure reverse proxy
   sudo nano /etc/nginx/sites-available/streamlit
   ```
   
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;
       
       location / {
           proxy_pass http://localhost:8501;
           proxy_http_version 1.1;
           proxy_set_header Upgrade $http_upgrade;
           proxy_set_header Connection 'upgrade';
           proxy_set_header Host $host;
           proxy_cache_bypass $http_upgrade;
       }
   }
   ```
   
   ```bash
   sudo ln -s /etc/nginx/sites-available/streamlit /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl restart nginx
   ```

### Option 2: AWS Elastic Beanstalk

1. **Install EB CLI**
   ```bash
   pip install awsebcli
   ```

2. **Initialize**
   ```bash
   eb init -p python-3.10 event-planning-simulator
   ```

3. **Create environment**
   ```bash
   eb create production
   ```

4. **Deploy**
   ```bash
   eb deploy
   ```

**URL:** http://event-planning-simulator.elasticbeanstalk.com

---

## 🖥 Custom Server (VPS)

### Prerequisites:
- Ubuntu 22.04 VPS
- Domain name (optional)

### Setup:

1. **Initial Setup**
   ```bash
   # Update system
   sudo apt update && sudo apt upgrade -y

   # Install Python and dependencies
   sudo apt install python3-pip python3-venv nginx certbot python3-certbot-nginx -y

   # Create app directory
   sudo mkdir -p /var/www/event-planning-simulator
   sudo chown $USER:$USER /var/www/event-planning-simulator
   cd /var/www/event-planning-simulator
   ```

2. **Deploy Application**
   ```bash
   # Clone repository
   git clone <repository-url> .

   # Setup virtual environment
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Create Systemd Service**
   ```bash
   sudo nano /etc/systemd/system/streamlit.service
   ```
   
   ```ini
   [Unit]
   Description=Event Planning Simulator
   After=network.target

   [Service]
   User=ubuntu
   Group=ubuntu
   WorkingDirectory=/var/www/event-planning-simulator
   Environment="PATH=/var/www/event-planning-simulator/venv/bin"
   ExecStart=/var/www/event-planning-simulator/venv/bin/streamlit run app.py --server.port=8501 --server.address=127.0.0.1

   [Install]
   WantedBy=multi-user.target
   ```
   
   ```bash
   # Enable and start service
   sudo systemctl daemon-reload
   sudo systemctl enable streamlit
   sudo systemctl start streamlit
   sudo systemctl status streamlit
   ```

4. **Configure Nginx**
   ```bash
   sudo nano /etc/nginx/sites-available/event-planning-simulator
   ```
   
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;

       location / {
           proxy_pass http://127.0.0.1:8501;
           proxy_http_version 1.1;
           proxy_set_header Upgrade $http_upgrade;
           proxy_set_header Connection 'upgrade';
           proxy_set_header Host $host;
           proxy_cache_bypass $http_upgrade;
           proxy_set_header X-Real-IP $remote_addr;
           proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
           proxy_set_header X-Forwarded-Proto $scheme;
       }
   }
   ```
   
   ```bash
   sudo ln -s /etc/nginx/sites-available/event-planning-simulator /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl restart nginx
   ```

5. **Setup SSL (HTTPS)**
   ```bash
   sudo certbot --nginx -d your-domain.com
   ```

**URL:** https://your-domain.com

---

## 🔧 Environment Variables

Untuk production, gunakan environment variables untuk sensitive data:

### .env (Local)
```env
ADMIN_EMAIL=aryhharyanto@proton.me
ADMIN_PASSWORD=secure_password
VERIFICATION_CODE=PREMIUM2026
PAYPAL_EMAIL=pradary@gmail.com
```

### Streamlit Secrets
```toml
# .streamlit/secrets.toml
[auth]
admin_email = "aryhharyanto@proton.me"
admin_password = "secure_password"
verification_code = "PREMIUM2026"

[payment]
paypal_email = "pradary@gmail.com"
```

### Access in Code
```python
import streamlit as st

# Method 1: Streamlit secrets
admin_email = st.secrets["auth"]["admin_email"]

# Method 2: Environment variables
import os
admin_email = os.getenv("ADMIN_EMAIL")
```

---

## 📊 Monitoring & Logging

### Application Logs

```python
import logging

logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logging.info("Simulation started")
logging.error("Error occurred", exc_info=True)
```

### Streamlit Analytics

```python
import streamlit as st

# Track usage
if 'page_views' not in st.session_state:
    st.session_state.page_views = 0
st.session_state.page_views += 1
```

### External Monitoring

- **Google Analytics:** Add tracking code
- **Sentry:** Error tracking
- **Datadog:** Application monitoring

---

## 🔒 Security

### Best Practices:

1. **Environment Variables**
   - Never commit secrets to git
   - Use `.gitignore` for sensitive files

2. **HTTPS**
   - Always use SSL in production
   - Use Let's Encrypt for free certificates

3. **Authentication**
   - Implement proper password hashing
   - Use JWT for API authentication

4. **Rate Limiting**
   ```python
   from streamlit_extras.app_logo import add_logo
   
   # Limit requests
   if 'request_count' not in st.session_state:
       st.session_state.request_count = 0
   
   if st.session_state.request_count > 100:
       st.error("Rate limit exceeded")
       st.stop()
   ```

5. **Input Validation**
   - Sanitize all user inputs
   - Validate data types and ranges

---

## 🚀 Performance Optimization

### Caching

```python
@st.cache_data
def load_data():
    return pd.read_csv('data.csv')

@st.cache_resource
def init_model():
    return load_optimization_model()
```

### Database Connection Pooling

```python
@st.cache_resource
def get_database_connection():
    return create_engine('postgresql://...')
```

### Lazy Loading

```python
if st.button("Run Simulation"):
    # Only load heavy libraries when needed
    from scipy.optimize import minimize
    result = minimize(...)
```

---

## 📈 Scaling

### Horizontal Scaling

```yaml
# docker-compose-scale.yml
version: '3.8'

services:
  app:
    image: event-planning-simulator
    deploy:
      replicas: 3
  
  nginx:
    image: nginx
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
```

### Load Balancer (Nginx)

```nginx
upstream streamlit_backend {
    server app1:8501;
    server app2:8501;
    server app3:8501;
}

server {
    listen 80;
    
    location / {
        proxy_pass http://streamlit_backend;
    }
}
```

---

## 🔄 CI/CD Pipeline

### GitHub Actions

```yaml
# .github/workflows/deploy.yml
name: Deploy to Production

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Deploy to Streamlit Cloud
      run: |
        # Streamlit Cloud auto-deploys on push
        echo "Deployed to Streamlit Cloud"
    
    - name: Notify
      run: |
        echo "Deployment successful"
```

---

## 📞 Support

Untuk bantuan deployment:

📧 **aryhharyanto@proton.me**

---

**Last Updated:** Januari 2026  
**Version:** 1.0.0
