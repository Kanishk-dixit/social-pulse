# Social Pulse: Deployment Guide

## Local Development

### Prerequisites
- Python 3.8 or higher
- pip package manager
- 4GB RAM minimum
- 1GB free disk space

### Setup
```bash
# Clone/download the project
cd social-pulse

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python run.py
```

## Streamlit Cloud (Free)

### Steps
1. Push code to GitHub repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Click "New app"
5. Select your repository
6. Set main file: `app.py`
7. Click "Deploy"

### Configuration
Create `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"

[server]
maxUploadSize = 200
enableCORS = false
```

## Heroku

### Prerequisites
- Heroku account
- Heroku CLI installed

### Files Needed

**Procfile**:
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

**runtime.txt**:
```
python-3.9.16
```

### Deployment
```bash
# Login to Heroku
heroku login

# Create app
heroku create social-pulse-app

# Deploy
git push heroku main

# Open app
heroku open
```

## Docker

### Dockerfile
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Build and Run
```bash
# Build image
docker build -t social-pulse .

# Run container
docker run -p 8501:8501 social-pulse

# Access at http://localhost:8501
```

### Docker Compose
```yaml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8501:8501"
    volumes:
      - ./data:/app/data
      - ./models:/app/models
    environment:
      - PYTHONUNBUFFERED=1
```

## AWS EC2

### Setup
```bash
# SSH into EC2 instance
ssh -i your-key.pem ec2-user@your-instance-ip

# Update system
sudo yum update -y

# Install Python
sudo yum install python3 python3-pip -y

# Clone repository
git clone your-repo-url
cd social-pulse

# Install dependencies
pip3 install -r requirements.txt

# Run with nohup
nohup streamlit run app.py --server.port=8501 &
```

### Security Group
Open ports:
- 22 (SSH)
- 8501 (Streamlit)
- 443 (HTTPS, if using SSL)

## AWS Elastic Beanstalk

### Configuration

**.ebextensions/python.config**:
```yaml
option_settings:
  aws:elasticbeanstalk:container:python:
    WSGIPath: app:app
  aws:elasticbeanstalk:application:environment:
    PYTHONPATH: "/var/app/current:$PYTHONPATH"
```

### Deploy
```bash
# Install EB CLI
pip install awsebcli

# Initialize
eb init -p python-3.9 social-pulse

# Create environment
eb create social-pulse-env

# Deploy
eb deploy

# Open
eb open
```

## Google Cloud Platform (Cloud Run)

### Dockerfile (optimized for Cloud Run)
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY . .

RUN pip install --no-cache-dir -r requirements.txt

ENV PORT=8080
EXPOSE 8080

CMD streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

### Deploy
```bash
# Build and push to Container Registry
gcloud builds submit --tag gcr.io/PROJECT_ID/social-pulse

# Deploy to Cloud Run
gcloud run deploy social-pulse \
  --image gcr.io/PROJECT_ID/social-pulse \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

## Azure App Service

### Deploy
```bash
# Login
az login

# Create resource group
az group create --name social-pulse-rg --location eastus

# Create app service plan
az appservice plan create --name social-pulse-plan \
  --resource-group social-pulse-rg --sku B1 --is-linux

# Create web app
az webapp create --resource-group social-pulse-rg \
  --plan social-pulse-plan --name social-pulse-app \
  --runtime "PYTHON|3.9"

# Deploy
az webapp up --name social-pulse-app
```

## Environment Variables

### Required
```bash
# None required for basic functionality
```

### Optional
```bash
# API Keys (if using real data sources)
TWITTER_API_KEY=your_key
TWITTER_API_SECRET=your_secret
REDDIT_CLIENT_ID=your_id
REDDIT_CLIENT_SECRET=your_secret

# Database (if using external DB)
DATABASE_URL=postgresql://user:pass@host:5432/dbname

# Model settings
MODEL_NAME=distilbert-base-uncased
BATCH_SIZE=32
CONFIDENCE_THRESHOLD=0.7
```

## Performance Optimization

### Caching
```python
# In app.py
@st.cache_data(ttl=300)  # Cache for 5 minutes
def load_data():
    return loader.get_sample_data()
```

### Lazy Loading
```python
@st.cache_resource
def load_model():
    return SentimentAnalyzer()
```

### Compression
```bash
# Enable gzip compression
streamlit run app.py --server.enableGzipCompression=true
```

## Monitoring

### Streamlit Built-in
- Access metrics at `http://your-app/_stcore/health`

### Custom Logging
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)
logger.info("Application started")
```

### External Monitoring
- **Datadog**: Application performance monitoring
- **Sentry**: Error tracking
- **Google Analytics**: User analytics

## Scaling

### Horizontal Scaling
```yaml
# Kubernetes deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: social-pulse
spec:
  replicas: 3
  selector:
    matchLabels:
      app: social-pulse
  template:
    metadata:
      labels:
        app: social-pulse
    spec:
      containers:
      - name: social-pulse
        image: your-image:latest
        ports:
        - containerPort: 8501
```

### Load Balancing
```yaml
# Kubernetes service.yaml
apiVersion: v1
kind: Service
metadata:
  name: social-pulse-service
spec:
  type: LoadBalancer
  ports:
  - port: 80
    targetPort: 8501
  selector:
    app: social-pulse
```

## Database Integration

### PostgreSQL
```python
# Add to requirements.txt
psycopg2-binary==2.9.9
sqlalchemy==2.0.23

# In src/data/data_loader.py
from sqlalchemy import create_engine

engine = create_engine(os.getenv('DATABASE_URL'))
df = pd.read_sql("SELECT * FROM posts", engine)
```

### Redis Caching
```python
# Add to requirements.txt
redis==5.0.1

# In app.py
import redis
r = redis.Redis(host='localhost', port=6379, db=0)

# Cache results
r.setex('sentiment_data', 300, df.to_json())
```

## CI/CD Pipeline

### GitHub Actions
```yaml
# .github/workflows/deploy.yml
name: Deploy to Production

on:
  push:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9
    - name: Install dependencies
      run: pip install -r requirements.txt
    - name: Run tests
      run: pytest tests/
  
  deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
    - name: Deploy to Streamlit Cloud
      run: |
        # Deployment commands here
```

## Security Best Practices

### 1. Environment Variables
```python
# Never commit secrets
# Use .env file (add to .gitignore)
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv('API_KEY')
```

### 2. Input Validation
```python
def validate_input(text):
    if len(text) > 1000:
        raise ValueError("Text too long")
    return text.strip()
```

### 3. Rate Limiting
```python
from functools import lru_cache
import time

@lru_cache(maxsize=100)
def rate_limited_analysis(text, timestamp):
    return analyzer.analyze_sentiment(text)
```

### 4. HTTPS
```bash
# Use SSL certificate
streamlit run app.py --server.sslCertFile=cert.pem --server.sslKeyFile=key.pem
```

## Troubleshooting

### Common Issues

**Port already in use**:
```bash
streamlit run app.py --server.port=8502
```

**Memory errors**:
```python
# Reduce batch size in config.yaml
batch_size: 16  # Instead of 32
```

**Slow loading**:
```python
# Add caching
@st.cache_data
def expensive_operation():
    pass
```

**Module not found**:
```bash
pip install -r requirements.txt --upgrade
```

## Cost Estimation

### Free Tier Options
- **Streamlit Cloud**: Free for public apps
- **Heroku**: Free tier (with limitations)
- **AWS Free Tier**: 12 months free (limited resources)

### Paid Options
- **Heroku Hobby**: $7/month
- **AWS EC2 t2.micro**: ~$10/month
- **Google Cloud Run**: Pay per use (~$5-20/month)
- **Azure App Service**: ~$13/month

## Backup and Recovery

### Data Backup
```bash
# Backup data directory
tar -czf backup-$(date +%Y%m%d).tar.gz data/ models/

# Upload to S3
aws s3 cp backup-*.tar.gz s3://your-bucket/backups/
```

### Model Versioning
```python
# Save model with timestamp
import datetime
timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
model_path = f"models/predictor_{timestamp}.pkl"
```

## Next Steps

1. ✅ Test locally
2. ✅ Choose deployment platform
3. ✅ Set up CI/CD
4. ✅ Configure monitoring
5. ✅ Add custom domain
6. ✅ Enable HTTPS
7. ✅ Set up backups
8. ✅ Monitor performance

---

**Need Help?** Check the main README.md or open an issue on GitHub.
