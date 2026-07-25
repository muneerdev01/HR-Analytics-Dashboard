# 🚀 Getting Started Guide

## 5-Minute Quick Start

### Step 1: Setup Environment

```bash
# Create project directory
mkdir hr-analytics-dashboard
cd hr-analytics-dashboard

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Prepare Data

1. Place `WA_Fn-UseC_-HR-Employee-Attrition.csv` in project root
2. Verify file exists:
```bash
ls -la WA_Fn-UseC_-HR-Employee-Attrition.csv
```

### Step 3: Run Dashboard

```bash
streamlit run app.py
```

The app opens automatically at `http://localhost:8501`

---

## Project Structure Explained

```
├── app.py                           # Main Streamlit application
│   ├── Page setup and configuration
│   ├── Sidebar navigation
│   └── Page rendering logic
│
├── data_processor.py                # Data processing engine
│   ├── HRDataProcessor class
│   ├── Data cleaning & validation
│   ├── Feature engineering
│   ├── KPI calculation
│   └── Analysis methods
│
├── visualizations.py                # Chart generation
│   ├── HRVisualizations class
│   ├── Enterprise-styled charts
│   └── 10+ chart types
│
├── utils.py                         # Helper utilities
│   ├── Formatting functions
│   ├── Validation functions
│   ├── Statistical analysis
│   ├── Export functions
│   └── Date utilities
│
├── requirements.txt                 # Python dependencies
├── README.md                        # Full documentation
├── DEPLOYMENT.md                    # Deployment guide
├── CONFIG.md                        # Configuration guide
└── GETTING_STARTED.md              # This file
```

---

## Understanding the Data Flow

### 1. Data Loading

```python
# app.py initializes data processor
processor = load_data()  # Loads CSV
processor.clean_data()   # Cleans & standardizes
processor.feature_engineering()  # Creates new features
```

### 2. Data Processing

```python
# data_processor.py
HRDataProcessor processes:
- Removes duplicates
- Handles missing values
- Creates feature columns
- Calculates metrics
```

### 3. Visualization

```python
# visualizations.py
Creates 10+ interactive charts:
- Attrition trends
- Department analysis
- Compensation analysis
- Performance metrics
```

### 4. Display

```python
# app.py renders:
- KPI dashboard
- Interactive charts
- Recommendation cards
- Detailed metrics tabs
```

---

## Key Features Overview

### 📊 Dashboard Pages

**1. Dashboard Overview**
- 8 KPI cards
- Top charts and insights
- Strategic recommendations

**2. Attrition Analysis**
- 4-chart attrition dashboard
- Trends, departments, age groups
- Heatmap analysis

**3. Workforce Analysis**
- Demographic pyramid
- Experience distribution
- Top job roles

**4. Compensation Analysis**
- Salary distributions
- Salary vs attrition scatter
- Department comparisons

**5. Performance Analytics**
- Performance ratings
- Overtime impact
- Work-life balance

**6. Detailed Metrics**
- Deep dive tables
- Correlation analysis
- Custom calculations

**7. Data Insights**
- Raw data preview
- Statistical summary
- Data quality metrics

### 🎯 Interactive Filters

All applied in real-time:
- Department
- Gender
- Job Role
- Age Range
- Salary Range
- Education Field

---

## Common Tasks

### Task 1: Change Color Scheme

Edit `visualizations.py`:

```python
# Line 13-18
COLOR_PRIMARY = '#0078D4'      # Change this to your color
COLOR_SECONDARY = '#107C10'
COLOR_DANGER = '#D13438'
```

### Task 2: Adjust Attrition Threshold

Edit `data_processor.py`:

```python
# Line ~270 in generate_recommendations()
if kpis['attrition_rate'] > 20:  # Change 20 to your threshold
    recommendations.append(...)
```

### Task 3: Add New Metric

Edit `app.py`, `render_kpi_dashboard()`:

```python
with col9:
    st.markdown(create_kpi_metric(
        "New Metric",
        f"{your_value}",
        "Description"
    ), unsafe_allow_html=True)
```

### Task 4: Create New Chart Type

Edit `visualizations.py`:

```python
@staticmethod
def new_chart_type(df):
    """Description"""
    # Create figure
    fig = go.Figure(...)
    # Update layout
    fig.update_layout(...)
    return fig
```

Then add to `app.py`:

```python
fig = HRVisualizations.new_chart_type(df_filtered)
st.plotly_chart(fig, use_container_width=True)
```

---

## Data Column Reference

Key columns in the CSV:

| Column | Type | Description |
|--------|------|-------------|
| Age | Numeric | Employee age |
| Attrition | Categorical | Yes/No |
| Department | Categorical | Sales/HR/R&D/etc |
| Gender | Categorical | Male/Female |
| JobRole | Categorical | Position |
| MonthlyIncome | Numeric | Salary |
| YearsAtCompany | Numeric | Tenure |
| PerformanceRating | Numeric | 1-4 rating |
| OverTimeFlag | Binary | 0/1 |
| EducationField | Categorical | Field of study |

See `data_processor.py` for feature engineering that creates:
- `salary_band`
- `age_group`
- `experience_level`
- `tenure_category`
- `worklife_score`
- `is_high_performer`
- `is_overtime`

---

## Troubleshooting

### Issue: "CSV file not found"

**Solution:**
```bash
# Verify file location
ls -la WA_Fn-UseC_-HR-Employee-Attrition.csv

# If in subdirectory, update app.py:
# Line in load_data():
processor = HRDataProcessor('path/to/WA_Fn-UseC_-HR-Employee-Attrition.csv')
```

### Issue: Charts not displaying

**Solution:**
```python
# Verify Plotly installation
pip install --upgrade plotly

# Check for missing data
print(df_filtered.head())
print(df_filtered.isnull().sum())
```

### Issue: Slow performance

**Solution:**
```python
# Clear cache and restart
# In terminal: Ctrl+C then run again

# Or add to config:
# .streamlit/config.toml
[client]
maxUploadSize = 100  # Reduce from 200
```

### Issue: Memory usage high

**Solution:**
- Filter data in sidebar
- Reduce chart rendering
- Close unnecessary browser tabs

---

## Performance Tips

### 1. Optimize Data Loading

```python
# Use data types
df['age'] = df['age'].astype('int8')  # Instead of int64
df['salary'] = df['salary'].astype('float32')
```

### 2. Cache Results

```python
@st.cache_resource  # Cache for entire session
def load_processor():
    return HRDataProcessor('data.csv')
```

### 3. Lazy Load Charts

```python
if st.checkbox('Show Performance Charts'):
    # Only load if checked
    st.plotly_chart(expensive_chart)
```

---

## Next Steps

### Beginner
- [ ] Run dashboard locally
- [ ] Explore all filters
- [ ] Review all pages
- [ ] Understand KPIs

### Intermediate
- [ ] Customize colors
- [ ] Adjust thresholds
- [ ] Add custom metrics
- [ ] Create new chart

### Advanced
- [ ] Deploy to cloud
- [ ] Add authentication
- [ ] Integrate database
- [ ] Setup alerts

---

## Resources

### Documentation
- [Streamlit Docs](https://docs.streamlit.io)
- [Plotly Docs](https://plotly.com/python)
- [Pandas Docs](https://pandas.pydata.org/docs)

### Tutorials
- [Streamlit Tutorial](https://docs.streamlit.io/library/get-started)
- [Plotly Tutorial](https://plotly.com/python/getting-started)
- [Python for Data Analysis](https://pandas.pydata.org/docs/getting_started/intro_tutorials)

### Community
- [Streamlit Forum](https://discuss.streamlit.io)
- [Stack Overflow](https://stackoverflow.com/questions/tagged/streamlit)
- [GitHub Discussions](https://github.com/streamlit/streamlit/discussions)

---

## Development Workflow

### 1. Clone/Create Project

```bash
git clone <repo> or mkdir project
cd project
```

### 2. Setup Environment

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Make Changes

Edit Python files and save

### 4. Test Locally

```bash
streamlit run app.py
```

Make changes → Save → Auto-reload in browser

### 5. Deploy

See DEPLOYMENT.md

---

## File Modifications Reference

### To Add New Filter

1. `app.py` - `sidebar_filters()`: Add selectbox
2. `data_processor.py` - `get_filtered_data()`: Add filter logic
3. Test in app

### To Add New Chart

1. `visualizations.py` - Add `@staticmethod`
2. `app.py` - Import and call in page render
3. Test in app

### To Add New KPI

1. `data_processor.py` - Add to `get_kpis()` or new method
2. `app.py` - Create KPI card in `render_kpi_dashboard()`
3. Test in app

### To Customize Styling

1. `visualizations.py` - Update COLOR_* constants
2. `app.py` - Update CSS in markdown
3. Test in app

---

## Best Practices

✅ **Do:**
- Keep functions focused and small
- Use descriptive variable names
- Add comments for complex logic
- Test changes locally first
- Cache expensive operations
- Handle missing data gracefully

❌ **Don't:**
- Hardcode values (use constants)
- Process large data in main loop
- Ignore error messages
- Leave print statements
- Modify data without copying
- Trust external data blindly

---

## Quick Reference Commands

```bash
# Virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate      # Windows

# Install packages
pip install streamlit pandas plotly numpy scipy scikit-learn

# Run app
streamlit run app.py

# Check versions
pip list | grep streamlit

# Update packages
pip install --upgrade streamlit

# Format code
pip install black
black app.py

# Lint code
pip install flake8
flake8 app.py
```

---

## Example Workflows

### Analyze Specific Department

1. Open dashboard
2. Select department in sidebar
3. Charts update automatically
4. Review department-specific insights

### Investigate Attrition

1. Go to "Attrition Analysis" page
2. Review all 4 charts
3. Check "Detailed Metrics" tab
4. Read recommendations

### Export Data

1. Go to "Data Insights" page
2. View table at bottom
3. Use browser's export feature
4. Or modify code to add export button

---

## Support

- **Documentation**: README.md, CONFIG.md, DEPLOYMENT.md
- **Code Comments**: Well-commented throughout
- **Error Messages**: Informative messages in UI
- **Logs**: Check console output

---

**You're ready to go!** 🎉

Start with `streamlit run app.py` and explore the dashboard.

For questions, check README.md or CONFIG.md.

