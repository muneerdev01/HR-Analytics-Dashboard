# ⚙️ Configuration Guide

## 🎨 Customize Colors & Branding

Edit `visualizations.py` to change the enterprise color scheme:

```python
class HRVisualizations:
    # Color palette - Enterprise Workday/PowerBI inspired
    COLOR_PRIMARY = '#0078D4'      # Microsoft Blue
    COLOR_SECONDARY = '#107C10'    # Green (Positive)
    COLOR_WARNING = '#FFB900'      # Orange (Warning)
    COLOR_DANGER = '#D13438'       # Red (Attrition)
    COLOR_LIGHT = '#F3F2F1'        # Light Gray
    COLOR_DARK = '#201F1E'         # Dark Gray
    
    COLORS_CATEGORICAL = [
        '#0078D4', '#107C10', '#FFB900', '#D13438', '#6B69D6',
        '#0063B1', '#D83B01', '#AC193D', '#5E548E', '#107C10'
    ]
```

### Recommended Color Schemes

**Workday-Inspired (Current)**
```python
COLOR_PRIMARY = '#0078D4'
COLOR_SECONDARY = '#107C10'
COLOR_DANGER = '#D13438'
```

**PowerBI Dark**
```python
COLOR_PRIMARY = '#1F77B4'
COLOR_SECONDARY = '#2CA02C'
COLOR_DANGER = '#D62728'
```

**Tableau**
```python
COLOR_PRIMARY = '#1F77B4'
COLOR_SECONDARY = '#2CA02C'
COLOR_DANGER = '#FF7F0E'
```

---

## 📊 Customize KPI Thresholds

Edit `data_processor.py` in `generate_recommendations()`:

```python
def generate_recommendations(self, df_filtered, kpis):
    recommendations = []
    
    # Attrition rate recommendations
    if kpis['attrition_rate'] > 20:  # Change from 20 to your threshold
        recommendations.append({
            'priority': 'HIGH',
            'category': 'Attrition Management',
            'recommendation': f"High attrition rate ({kpis['attrition_rate']:.1f}%).",
            'impact': 'Reduce attrition by 5-10%'
        })
```

### Recommended Thresholds

| Metric | Warning | Critical |
|--------|---------|----------|
| Attrition Rate | 15% | 20%+ |
| Overtime % | 30% | 50%+ |
| Salary Gap | 20% | 40%+ |
| High Performer Attrition | 5% | 10%+ |

---

## 🗂️ Modify Data Fields

### Add New Filter

Edit `app.py` - `sidebar_filters()` function:

```python
def sidebar_filters(processor):
    with st.sidebar:
        # Add new filter
        locations = ['All'] + sorted(processor.df['location'].unique().tolist())
        filters['location'] = st.selectbox('Location', locations)
        
        return filters
```

### Update Filter Application

Edit `data_processor.py` - `get_filtered_data()` method:

```python
def get_filtered_data(self, filters):
    df_filtered = self.df.copy()
    
    # Add new filter logic
    if filters.get('location') and filters['location'] != 'All':
        df_filtered = df_filtered[df_filtered['location'] == filters['location']]
    
    return df_filtered
```

---

## 📈 Add Custom Metrics

### Create New KPI

Edit `data_processor.py`:

```python
def get_kpis(self):
    kpis = {
        # ... existing KPIs ...
        'voluntary_attrition': self.calculate_voluntary_attrition(),
        'promotion_rate': self.calculate_promotion_rate(),
    }
    return kpis

def calculate_voluntary_attrition(self):
    # Custom calculation
    return voluntary_attrited / total_attrited * 100
```

### Display New KPI

Edit `app.py`:

```python
col9, col10 = st.columns(2)

with col9:
    st.markdown(create_kpi_metric(
        "Voluntary Attrition",
        f"{kpis['voluntary_attrition']:.1f}%",
        "Resignations only"
    ), unsafe_allow_html=True)
```

---

## 📊 Add Custom Visualizations

### Create New Chart

Edit `visualizations.py`:

```python
@staticmethod
def custom_chart(df):
    """Custom analysis chart"""
    # Process data
    chart_data = df.groupby('category')['metric'].sum()
    
    # Create figure
    fig = go.Figure(data=[
        go.Bar(x=chart_data.index, y=chart_data.values)
    ])
    
    fig.update_layout(
        title='Custom Analysis',
        template='plotly_white',
        height=400
    )
    
    return fig
```

### Integrate into Dashboard

Edit `app.py`:

```python
elif page == "Custom Analysis":
    st.markdown("## 📊 Custom Analysis")
    fig = HRVisualizations.custom_chart(df_filtered)
    st.plotly_chart(fig, use_container_width=True)
```

---

## 🔐 Authentication Setup

### Basic Authentication

Create `auth_config.py`:

```python
import streamlit as st
import hmac

def check_password():
    """Returns True if user is authenticated"""
    if "password_correct" not in st.session_state:
        st.session_state.password_correct = False
    
    if not st.session_state.password_correct:
        st.text_input(
            "Enter password",
            type="password",
            on_change=password_entered,
            key="password"
        )
        return False
    
    return True

def password_entered():
    if st.session_state.password == st.secrets.get("password", "demo"):
        st.session_state.password_correct = True
    else:
        st.session_state.password_correct = False

# In app.py main():
if check_password():
    main()
```

### SSO Integration (Enterprise)

```python
from authlib.integrations.stramlit_client import OAuth2Session

def setup_oauth():
    oauth = OAuth2Session(
        client_id=st.secrets["client_id"],
        client_secret=st.secrets["client_secret"],
        authorize_url="https://your-auth-provider.com/authorize",
        token_endpoint="https://your-auth-provider.com/token"
    )
    return oauth
```

---

## 💾 Database Integration

### Setup SQLite

```python
import sqlite3

def init_db():
    """Initialize database"""
    conn = sqlite3.connect('hr_analytics.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS metrics (
            id INTEGER PRIMARY KEY,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            total_employees INTEGER,
            attrition_rate FLOAT,
            avg_salary FLOAT
        )
    ''')
    
    conn.commit()
    return conn
```

### Store Metrics History

```python
def store_metrics(conn, kpis):
    """Store KPIs in database"""
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO metrics (total_employees, attrition_rate, avg_salary)
        VALUES (?, ?, ?)
    ''', (kpis['total_employees'], kpis['attrition_rate'], kpis['avg_salary']))
    conn.commit()
```

---

## 📧 Email Notifications

### Setup Email Alerts

Create `notifications.py`:

```python
import smtplib
from email.mime.text import MIMEText

def send_alert(recipients, subject, body):
    """Send email alert"""
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = 'hr-analytics@company.com'
    msg['To'] = ', '.join(recipients)
    
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(st.secrets["email"], st.secrets["email_password"])
        server.send_message(msg)
```

### Trigger Alerts

```python
if kpis['attrition_rate'] > 20:
    send_alert(
        recipients=['hr_team@company.com'],
        subject='High Attrition Alert',
        body=f"Current attrition rate: {kpis['attrition_rate']:.1f}%"
    )
```

---

## 📋 Report Export

### Export to CSV

```python
def export_metrics_csv(df, filename):
    """Export data to CSV"""
    csv = df.to_csv(index=False)
    st.download_button(
        label="Download CSV",
        data=csv,
        file_name=filename,
        mime="text/csv"
    )
```

### Export to PDF

```python
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

def export_metrics_pdf(kpis, filename):
    """Export metrics to PDF"""
    pdf_file = SimpleDocTemplate(filename, pagesize=letter)
    story = []
    
    story.append(Paragraph(f"Total Employees: {kpis['total_employees']}", style))
    story.append(Spacer(1, 12))
    story.append(Paragraph(f"Attrition Rate: {kpis['attrition_rate']:.1f}%", style))
    
    pdf_file.build(story)
```

---

## 🔄 Data Refresh Strategy

### Manual Refresh

```python
if st.button("🔄 Refresh Data"):
    st.cache_resource.clear()
    st.cache_data.clear()
    st.rerun()
```

### Automatic Refresh

```python
import time
from datetime import datetime

# Add to app.py
col1, col2 = st.columns([4, 1])

with col2:
    refresh_interval = st.selectbox("Auto-refresh", ["Off", "1 min", "5 min", "15 min"])

if refresh_interval != "Off":
    # Implement auto-refresh logic
    st.rerun()
```

---

## 🌐 Multi-Language Support

Create `i18n.py`:

```python
TRANSLATIONS = {
    'en': {
        'total_employees': 'Total Employees',
        'attrition_rate': 'Attrition Rate',
        'avg_salary': 'Average Salary',
    },
    'es': {
        'total_employees': 'Total de Empleados',
        'attrition_rate': 'Tasa de Deserción',
        'avg_salary': 'Salario Promedio',
    }
}

def get_text(key, language='en'):
    return TRANSLATIONS.get(language, {}).get(key, key)
```

---

## 🎯 Department-Specific Dashboards

### Department Filter

```python
# In sidebar
if st.session_state.user_role == 'manager':
    user_department = get_user_department(st.session_state.username)
    df_filtered = df_filtered[df_filtered['department'] == user_department]
```

---

## 📱 Mobile Optimization

```python
# In app.py
st.set_page_config(
    page_title="HR Analytics",
    layout="wide",
    initial_sidebar_state="collapsed"  # Better for mobile
)
```

---

## 🔧 Advanced Customization

### Modify Page Layout

```python
# app.py
st.set_page_config(
    page_title="HR Analytics Dashboard",
    page_icon="👥",
    layout="wide",  # or "centered"
    initial_sidebar_state="expanded"
)
```

### Custom CSS

```python
st.markdown("""
<style>
    /* Your custom CSS here */
    .main {
        padding: 2rem;
    }
</style>
""", unsafe_allow_html=True)
```

---

## 📝 Environment Variables

Create `.env` file:

```env
# Data
DATA_FILE=WA_Fn-UseC_-HR-Employee-Attrition.csv

# Email
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_ADDRESS=your-email@gmail.com
EMAIL_PASSWORD=your-app-password

# Database
DB_PATH=hr_analytics.db

# Logging
LOG_LEVEL=INFO
```

Load in app:

```python
from dotenv import load_dotenv
import os

load_dotenv()
DATA_FILE = os.getenv('DATA_FILE')
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
```

---

## ✅ Configuration Checklist

- [ ] Customize color scheme
- [ ] Set KPI thresholds
- [ ] Add custom metrics
- [ ] Setup authentication
- [ ] Configure email alerts
- [ ] Enable data export
- [ ] Setup database (optional)
- [ ] Configure logging
- [ ] Set environment variables
- [ ] Test all filters
- [ ] Verify visualizations
- [ ] Test on mobile

---

**Configuration Ready!** ⚙️
