# 🔬 Advanced Usage Guide

## Custom Analysis & Extensions

### 1. Predictive Attrition Model

```python
# predictive_model.py
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
import pandas as pd

class AttritionPredictor:
    def __init__(self, df):
        self.df = df
        self.model = None
        self.encoders = {}
    
    def prepare_data(self):
        """Prepare data for modeling"""
        df = self.df.copy()
        
        # Encode categorical variables
        categorical_cols = df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            le = LabelEncoder()
            df[col] = le.fit_transform(df[col])
            self.encoders[col] = le
        
        return df
    
    def train(self):
        """Train prediction model"""
        df = self.prepare_data()
        
        # Prepare X and y
        X = df.drop('attrition', axis=1)
        y = (df['attrition'] == 'Yes').astype(int)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Train model
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.model.fit(X_train, y_train)
        
        # Score
        train_score = self.model.score(X_train, y_train)
        test_score = self.model.score(X_test, y_test)
        
        return {
            'train_accuracy': train_score,
            'test_accuracy': test_score,
            'feature_importance': dict(zip(
                X.columns,
                self.model.feature_importances_
            ))
        }
    
    def predict_attrition_risk(self, employee_data):
        """Predict attrition risk for employee"""
        if self.model is None:
            self.train()
        
        # Prepare data
        df_pred = employee_data.copy()
        for col in self.encoders:
            if col in df_pred.columns:
                df_pred[col] = self.encoders[col].transform(df_pred[col])
        
        # Predict probability
        prob = self.model.predict_proba(df_pred)[0][1]
        
        return prob

# Add to app.py
if page == "Predictive Analytics":
    st.markdown("## 🔮 Attrition Risk Prediction")
    
    predictor = AttritionPredictor(df_filtered)
    metrics = predictor.train()
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Model Accuracy", f"{metrics['train_accuracy']:.1%}")
    with col2:
        st.metric("Test Accuracy", f"{metrics['test_accuracy']:.1%}")
    
    st.markdown("### Feature Importance")
    importance_df = pd.DataFrame(
        list(metrics['feature_importance'].items()),
        columns=['Feature', 'Importance']
    ).sort_values('Importance', ascending=False).head(10)
    
    st.bar_chart(importance_df.set_index('Feature'))
```

---

## 2. Cohort Analysis

```python
# cohort_analysis.py
import pandas as pd

def cohort_analysis(df, date_col, metric_col):
    """
    Perform cohort analysis
    
    Args:
        df: DataFrame with hiring data
        date_col: Column with hire dates
        metric_col: Metric to analyze (e.g., 'attrition')
    """
    # Create cohorts by hire month
    df['cohort'] = df[date_col].dt.to_period('M')
    
    # Pivot to cohort table
    cohort_data = df.pivot_table(
        index='cohort',
        columns='tenure_months',
        values=metric_col,
        aggfunc='sum'
    )
    
    # Calculate retention (as percentage)
    cohort_size = df.groupby('cohort').size()
    cohort_retention = cohort_data.div(cohort_size, axis=0) * 100
    
    return cohort_retention

# Usage in app.py
if st.checkbox("Show Cohort Analysis"):
    cohort_df = cohort_analysis(processor.df, 'hire_date', 'active_status')
    st.heatmap(cohort_df, cmap='RdYlGn')
```

---

## 3. Multi-dimensional Analysis

```python
# advanced_analytics.py
def multi_dimensional_analysis(df):
    """
    Analyze attrition across multiple dimensions
    Returns: Comprehensive analysis dictionary
    """
    
    analysis = {
        'by_department_and_role': df.groupby(['department', 'jobrole']).agg({
            'attrition': lambda x: (x == 'Yes').sum() / len(x) * 100,
            'monthlyincome': 'mean',
            'age': 'mean'
        }).round(2),
        
        'by_department_and_gender': df.groupby(['department', 'gender']).agg({
            'attrition': lambda x: (x == 'Yes').sum() / len(x) * 100,
            'monthlyincome': 'mean'
        }).round(2),
        
        'by_performance_and_overtime': df.groupby(
            ['performancerating', 'overtimeflag']
        ).agg({
            'attrition': lambda x: (x == 'Yes').sum() / len(x) * 100,
            'age': 'mean',
            'yearsatcompany': 'mean'
        }).round(2),
    }
    
    return analysis

# Visualization
def visualize_multi_dimensional(analysis):
    """Create interactive analysis visualization"""
    fig = make_subplots(
        rows=1, cols=3,
        subplot_titles=list(analysis.keys())
    )
    
    # Add traces for each analysis
    for idx, (title, data) in enumerate(analysis.items(), 1):
        # Create heatmap
        pass
    
    return fig
```

---

## 4. Segmentation Analysis

```python
# segmentation.py
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

def employee_segmentation(df, n_clusters=4):
    """
    Segment employees using K-means clustering
    """
    
    # Select features
    features = ['age', 'monthlyincome', 'yearsatcompany', 'performancerating']
    X = df[features].copy()
    
    # Standardize
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Cluster
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    df['segment'] = kmeans.fit_predict(X_scaled)
    
    # Analyze segments
    segments = df.groupby('segment').agg({
        'attrition': lambda x: (x == 'Yes').sum() / len(x) * 100,
        'age': 'mean',
        'monthlyincome': 'mean',
        'yearsatcompany': 'mean'
    }).round(2)
    
    return df, segments

# Add to dashboard
if st.checkbox("Show Employee Segments"):
    df_segments, segment_stats = employee_segmentation(df_filtered)
    
    st.markdown("### Segment Analysis")
    st.dataframe(segment_stats)
    
    fig = px.scatter_3d(
        df_segments,
        x='age',
        y='monthlyincome',
        z='yearsatcompany',
        color='segment',
        title='3D Employee Segmentation'
    )
    st.plotly_chart(fig)
```

---

## 5. Benchmarking Analysis

```python
# benchmarking.py
def benchmark_against_target(df, targets):
    """
    Compare actual metrics against targets
    
    Args:
        df: Data
        targets: Dict of target metrics
    """
    
    actual = {
        'attrition_rate': (df['attrition'] == 'Yes').sum() / len(df) * 100,
        'avg_salary': df['monthlyincome'].mean(),
        'avg_age': df['age'].mean(),
        'high_performer_pct': (df['performancerating'] >= 3).sum() / len(df) * 100
    }
    
    benchmark = {}
    for metric, actual_val in actual.items():
        target_val = targets.get(metric, actual_val)
        variance = ((actual_val - target_val) / target_val * 100) if target_val != 0 else 0
        
        benchmark[metric] = {
            'actual': actual_val,
            'target': target_val,
            'variance': variance,
            'status': '✅' if abs(variance) < 5 else '⚠️' if abs(variance) < 10 else '❌'
        }
    
    return benchmark

# Usage
targets = {
    'attrition_rate': 10,
    'avg_salary': 6500,
    'avg_age': 38,
    'high_performer_pct': 40
}

benchmark = benchmark_against_target(df_filtered, targets)

# Display
st.markdown("### Performance vs Target")
for metric, stats in benchmark.items():
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(metric.replace('_', ' ').title(), f"{stats['actual']:.1f}")
    with col2:
        st.text(f"Target: {stats['target']:.1f}")
    with col3:
        st.text(f"Variance: {stats['variance']:.1f}%")
    with col4:
        st.text(stats['status'])
```

---

## 6. Time Series Analysis

```python
# time_series.py
def time_series_analysis(df, date_col, metric_col, freq='M'):
    """
    Perform time series analysis
    """
    
    # Ensure date column is datetime
    df[date_col] = pd.to_datetime(df[date_col])
    
    # Resample by frequency
    ts = df.set_index(date_col).resample(freq)[metric_col].mean()
    
    # Calculate trend
    trend = ts.rolling(window=3).mean()
    
    # Calculate volatility
    volatility = ts.rolling(window=3).std()
    
    return {
        'values': ts,
        'trend': trend,
        'volatility': volatility
    }

# Visualization
def plot_time_series(ts_data):
    """Plot time series with trend"""
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=ts_data['values'].index,
        y=ts_data['values'],
        name='Actual',
        mode='lines'
    ))
    
    fig.add_trace(go.Scatter(
        x=ts_data['trend'].index,
        y=ts_data['trend'],
        name='Trend',
        mode='lines'
    ))
    
    return fig
```

---

## 7. Custom Export Reports

```python
# reporting.py
from reportlab.lib.pagesizes import letter, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

def generate_executive_report(kpis, recommendations, filename='hr_report.pdf'):
    """
    Generate comprehensive PDF report
    """
    
    doc = SimpleDocTemplate(filename, pagesize=landscape(letter))
    elements = []
    styles = getSampleStyleSheet()
    
    # Title
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='#0078D4',
        spaceAfter=30,
        alignment=1  # Center
    )
    elements.append(Paragraph("HR Analytics Report", title_style))
    elements.append(Spacer(1, 0.3*inch))
    
    # KPI Section
    elements.append(Paragraph("Key Performance Indicators", styles['Heading2']))
    kpi_data = [
        ['Metric', 'Value'],
        ['Total Employees', f"{kpis['total_employees']:,}"],
        ['Attrition Rate', f"{kpis['attrition_rate']:.1f}%"],
        ['Retention Rate', f"{kpis['retention_rate']:.1f}%"],
        ['Average Salary', f"${kpis['avg_salary']:,.0f}"],
        ['Average Age', f"{kpis['avg_age']:.1f} years"],
    ]
    
    kpi_table = Table(kpi_data)
    kpi_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), '#0078D4'),
        ('TEXTCOLOR', (0, 0), (-1, 0), 'white'),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('GRID', (0, 0), (-1, -1), 1, '#cccccc'),
    ]))
    
    elements.append(kpi_table)
    elements.append(Spacer(1, 0.3*inch))
    
    # Recommendations Section
    elements.append(Paragraph("Strategic Recommendations", styles['Heading2']))
    for rec in recommendations[:5]:
        elements.append(Paragraph(
            f"<b>[{rec['priority']}]</b> {rec['recommendation']}",
            styles['Normal']
        ))
    
    # Build PDF
    doc.build(elements)
    
    return filename

# Usage
report_file = generate_executive_report(kpis, recommendations)
st.download_button(
    label="Download Executive Report",
    data=open(report_file, 'rb'),
    file_name=report_file,
    mime="application/pdf"
)
```

---

## 8. Integration with External Data

```python
# external_data.py
import requests
import sqlite3

def fetch_market_data(job_role):
    """
    Fetch market salary data from external API
    """
    # Example: Using Glassdoor API or similar
    api_url = f"https://api.example.com/salary/{job_role}"
    
    try:
        response = requests.get(api_url)
        return response.json()
    except Exception as e:
        st.error(f"Error fetching market data: {e}")
        return None

def store_market_data(db_path, data):
    """
    Store market data in SQLite
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS market_salary (
            job_role TEXT,
            market_salary FLOAT,
            last_updated DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    for job_role, salary in data.items():
        cursor.execute(
            'INSERT INTO market_salary (job_role, market_salary) VALUES (?, ?)',
            (job_role, salary)
        )
    
    conn.commit()
    return conn

# Add salary benchmarking
def salary_gap_analysis(df, market_data):
    """
    Compare internal salaries to market
    """
    df_gap = df.copy()
    df_gap['market_salary'] = df_gap['jobrole'].map(market_data)
    df_gap['salary_gap'] = ((df_gap['monthlyincome'] - df_gap['market_salary']) / 
                            df_gap['market_salary'] * 100)
    
    return df_gap
```

---

## 9. Real-time Alerts

```python
# alerts.py
import smtplib
from email.mime.text import MIMEText

def check_alert_conditions(kpis, thresholds):
    """
    Check if any metrics exceed thresholds
    """
    alerts = []
    
    conditions = {
        'attrition': (kpis['attrition_rate'], thresholds['attrition_max']),
        'salary': (kpis['avg_salary'], thresholds['salary_min']),
        'overtime': (kpis['overtime_pct'], thresholds['overtime_max']),
    }
    
    for metric, (actual, threshold) in conditions.items():
        if actual > threshold:
            alerts.append({
                'metric': metric,
                'value': actual,
                'threshold': threshold,
                'severity': 'HIGH' if actual > threshold * 1.2 else 'MEDIUM'
            })
    
    return alerts

def send_alerts(alerts, email_recipients):
    """
    Send email alerts
    """
    if not alerts:
        return
    
    smtp_server = "smtp.gmail.com"
    smtp_port = 587
    sender_email = "hr-analytics@company.com"
    
    # Create message
    message = "HR ANALYTICS ALERTS\n\n"
    for alert in alerts:
        message += f"[{alert['severity']}] {alert['metric']}: {alert['value']:.1f}\n"
    
    # Send email
    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        msg = MIMEText(message)
        msg['Subject'] = f"HR Analytics Alert - {len(alerts)} items"
        msg['To'] = ', '.join(email_recipients)
        server.sendmail(sender_email, email_recipients, msg.as_string())
        server.quit()
    except Exception as e:
        print(f"Failed to send alerts: {e}")
```

---

## 10. Dashboard Scheduling

```python
# scheduler.py (requires APScheduler)
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime

def scheduled_analysis():
    """Run analysis on schedule"""
    processor = HRDataProcessor('data.csv')
    kpis = processor.get_kpis()
    
    # Store metrics
    store_metrics_db(kpis, datetime.now())
    
    # Check alerts
    alerts = check_alert_conditions(kpis, THRESHOLDS)
    if alerts:
        send_alerts(alerts, EMAIL_RECIPIENTS)

def start_scheduler():
    """Start background scheduler"""
    scheduler = BackgroundScheduler()
    scheduler.add_job(scheduled_analysis, 'interval', hours=1)
    scheduler.start()
    return scheduler

# Usage
if __name__ == "__main__":
    scheduler = start_scheduler()
    streamlit_app()
```

---

## Performance Optimization Tips

### 1. Data Caching
```python
@st.cache_data(ttl=3600)
def cached_analysis(filters_key):
    return processor.get_filtered_data(filters_key)
```

### 2. Lazy Loading
```python
if st.checkbox("Load Advanced Analytics"):
    perform_expensive_calculation()
```

### 3. Database Indexing
```python
cursor.execute('CREATE INDEX idx_dept ON employees(department)')
```

### 4. Vectorized Operations
```python
# Good
df['salary_band'] = pd.cut(df['salary'], bins=[...])

# Avoid
for i in range(len(df)):
    if df.loc[i, 'salary'] < 5000:
        df.loc[i, 'salary_band'] = 'Low'
```

---

## Best Practices for Extensions

✅ **Do:**
- Keep functions modular
- Use type hints
- Add docstrings
- Test thoroughly
- Cache results
- Handle edge cases

❌ **Don't:**
- Modify core data
- Leave debug prints
- Ignore errors
- Create tight coupling
- Use global variables
- Trust external data

---

This guide enables building production-ready HR analytics extensions!

