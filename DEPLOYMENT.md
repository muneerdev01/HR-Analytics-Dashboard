# 🚀 Deployment Guide

## Production Deployment Options

### 1. Streamlit Cloud (Recommended for Quick Start)

**Easiest option with zero infrastructure**

#### Steps:

1. **Create GitHub Repository**
```bash
git init
git add .
git commit -m "Initial HR Analytics Dashboard"
git remote add origin https://github.com/YOUR-USERNAME/hr-analytics-dashboard.git
git push -u origin main
```

2. **Create `.streamlit/config.toml`**
```toml
[theme]
primaryColor = "#0078D4"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
font = "sans serif"

[client]
showErrorDetails = false
maxUploadSize = 200

[logger]
level = "info"
```

3. **Deploy to Streamlit Cloud**
- Go to https://share.streamlit.io
- Connect GitHub repository
- Select main branch and `app.py` as entry point
- Click Deploy
- Application live in 2-3 minutes

#### Costs:
- Free tier: 1 app, 1 GB storage
- Paid tier: Starting at $5/month

---

### 2. Docker Deployment (AWS, Azure, GCP)

**For full control and enterprise requirements**

#### Create `Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    build-essential curl && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p ~/.streamlit && echo "\
[server]\n\
port = 8501\n\
headless = true\n\
enableCORS = false\n\
" > ~/.streamlit/config.toml

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

CMD ["streamlit", "run", "app.py"]
```

#### Build and Run

```bash
docker build -t hr-analytics-dashboard .
docker run -p 8501:8501 hr-analytics-dashboard
```

---

### 3. Linux Server Deployment

#### Create Systemd Service

```ini
[Unit]
Description=HR Analytics Dashboard
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/var/www/hr-analytics
Environment="PATH=/var/www/hr-analytics/venv/bin"
ExecStart=/var/www/hr-analytics/venv/bin/streamlit run app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

#### Start Service

```bash
sudo systemctl enable hr-analytics
sudo systemctl start hr-analytics
```

---

### 4. Performance Optimization

#### Enable Caching

```python
@st.cache_resource(ttl=3600)
def load_data():
    return HRDataProcessor('data.csv')
```

#### Optimize Configuration

```toml
[client]
maxUploadSize = 200

[logger]
level = "warning"
```

---

### 5. Security Best Practices

- [ ] Enable HTTPS/SSL
- [ ] Set strong passwords
- [ ] Implement authentication
- [ ] Configure firewall rules
- [ ] Enable audit logging
- [ ] Regular updates
- [ ] Data encryption
- [ ] Backup strategy

---

### 6. Monitoring

#### Health Check

```bash
curl http://localhost:8501/_stcore/health
```

#### Logging

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('hr_analytics.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
```

---

### Deployment Comparison

| Option | Time | Cost | Scalability |
|--------|------|------|-------------|
| Streamlit Cloud | 5 min | Free-$5/mo | Medium |
| Docker | 15 min | $20-50/mo | High |
| Linux Server | 45 min | $5-10/mo | Low |

---

**Deployment Complete!** 🚀
