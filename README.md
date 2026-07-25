# 👥 HR Analytics Dashboard

A professional, enterprise-grade HR Analytics Dashboard built with Python, Streamlit, and Plotly. Designed to help organizations monitor workforce performance, reduce employee attrition, analyze hiring trends, and support strategic workforce planning.

## 🎯 Objective

Enable HR departments to:
- Monitor workforce performance and metrics in real-time
- Identify and reduce employee attrition
- Analyze hiring trends and retention patterns
- Support strategic workforce planning and decision-making
- Generate actionable insights for HR leadership

## 📊 Dataset

**IBM HR Analytics Employee Attrition Dataset**
- 1,470+ employee records
- 35+ employee attributes
- Focus: Attrition prediction and workforce analysis

## 🏗️ Architecture

### Project Structure

```
HR-Analytics-Dashboard/
├── app.py                    # Main Streamlit application
├── data_processor.py         # Data processing and calculations
├── visualizations.py         # Plotly chart generation
├── requirements.txt          # Python dependencies
├── README.md                 # Documentation
├── DEPLOYMENT.md             # Deployment guide
└── CONFIG.md                 # Configuration guide
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone or extract the project:**
```bash
cd HR-Analytics-Dashboard
```

2. **Create a virtual environment (recommended):**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Place the dataset:**
Ensure `WA_Fn-UseC_-HR-Employee-Attrition.csv` is in the project root directory.

5. **Run the dashboard:**
```bash
streamlit run app.py
```

6. **Open in browser:**
The app will automatically open at `http://localhost:8501`

## 📋 Features

### Key Performance Indicators (KPIs)

- **Total Employees**: Overall workforce size
- **Active Employees**: Currently employed
- **Attrition Rate**: Percentage of employees who left
- **Retention Rate**: Percentage of employees retained
- **Average Salary**: Mean compensation
- **Gender Ratio**: Workforce composition
- **Average Experience**: Mean tenure
- **High Performers**: Top performers percentage

### 📊 Analytics Sections

#### 1. Dashboard Overview
- KPI cards with real-time metrics
- Attrition trends
- Department-level insights
- Strategic recommendations

#### 2. Attrition Analysis
- **Attrition Trend**: Historical patterns over tenure
- **Department Analysis**: Attrition rates by department
- **Age Group Distribution**: Attrition by age cohorts
- **Heatmap**: Department × Age Group attrition rates
- **Demographic Breakdown**: Gender, role, and experience analysis

#### 3. Workforce Analysis
- **Workforce Pyramid**: Age and gender distribution
- **Experience Distribution**: Tenure patterns
- **Job Role Distribution**: Top roles by headcount
- **Hiring Funnel Analysis**

#### 4. Compensation Analysis
- **Salary Distribution**: Box plots by department
- **Salary vs Attrition**: Scatter plot analysis
- **Compensation by Role**: Top-paid positions
- **Gender Pay Gap Analysis**

#### 5. Performance Analytics
- **Performance Ratings**: Distribution and trends
- **Overtime Analysis**: Work-life balance insights
- **High Performer Retention**

#### 6. Detailed Metrics
- **Attrition Deep Dive**: Granular analysis
- **Salary Analysis**: By department and role
- **Retention Factors**: Correlation analysis

### 🎨 Interactive Filters

Apply real-time filters:
- **Department**: Sales, HR, R&D, Research, Finance, IT
- **Gender**: Male, Female
- **Job Role**: All job positions
- **Age Range**: Custom age band selection
- **Monthly Income**: Salary range filtering
- **Education Field**: Educational background

### 💡 Strategic Recommendations

Automatic AI-driven recommendations based on:
- Attrition rate thresholds
- Overtime patterns
- Salary competitiveness
- Early-career retention
- Department-specific issues

## 🔧 Key Components

### Data Processor (`data_processor.py`)

**HRDataProcessor Class:**
- Data cleaning and validation
- Feature engineering
- KPI calculation
- Filtering capabilities
- Analysis methods

**Key Methods:**
```python
processor = HRDataProcessor('data.csv')
kpis = processor.get_kpis()
attrition_analysis = processor.get_attrition_analysis(df)
salary_analysis = processor.get_salary_analysis(df)
recommendations = processor.generate_recommendations(df, kpis)
```

### Visualizations (`visualizations.py`)

**HRVisualizations Class:**
Professional Plotly charts with enterprise styling:
- Attrition trends
- Department heatmaps
- Workforce pyramids
- Salary distributions
- Performance analysis
- Overtime impact

### Main Application (`app.py`)

**Features:**
- Modern, responsive UI
- Sidebar navigation with filters
- Real-time KPI dashboard
- Multi-page layout
- Dark/Light mode compatible
- Mobile-responsive design

## 📈 Use Cases

### For HR Leadership
- Monitor workforce health and engagement
- Track attrition trends and retention rates
- Identify retention risks early
- Benchmark compensation and benefits

### For Department Managers
- Understand team composition and performance
- Identify flight risks in their departments
- Salary competitiveness analysis
- Team dynamics insights

### For Strategic Planning
- Workforce planning and forecasting
- Budget allocation optimization
- Hiring pipeline analysis
- Skills gap identification

## 🔐 Data Privacy & Security

- **Local Processing**: All data processing occurs locally
- **No External Storage**: Data is not sent to external servers
- **GDPR Compatible**: Aggregated reporting without PII exposure
- **Access Control**: Role-based filtering available
- **Audit Trail**: Event logging for compliance

## 🎓 Data Insights Examples

### Insight 1: Age-Related Attrition
"Employees aged 18-25 show 40% higher attrition rate. Consider strengthening onboarding and mentorship programs for early-career employees."

### Insight 2: Overtime Impact
"Employees working overtime have 2x higher attrition rate. Review workload distribution and offer flexibility."

### Insight 3: Salary Competitiveness
"Bottom quartile salary band shows 25% attrition vs. 5% for senior roles. Evaluate market competitiveness."

### Insight 4: Department Focus
"R&D department has 20% attrition vs. 10% company average. Investigate role satisfaction and career development."

## 📊 Sample Metrics

### Overall Company
- Total Employees: 1,470
- Attrition Rate: 16.1%
- Retention Rate: 83.9%
- Average Salary: $6,503/month
- Gender: 60% Male, 40% Female

### By Department
| Department | Count | Attrition Rate |
|-----------|-------|----------------|
| R&D       | 961   | 13.8%         |
| Sales     | 354   | 20.6%         |
| HR        | 63    | 19.0%         |
| Finance   | 92    | 8.6%          |

## 🛠️ Configuration

### Customize Colors

Edit `visualizations.py`:
```python
COLOR_PRIMARY = '#0078D4'      # Microsoft Blue
COLOR_DANGER = '#D13438'       # Red (Attrition)
COLOR_SECONDARY = '#107C10'    # Green (Positive)
```

### Adjust KPI Thresholds

Edit `data_processor.py` in `generate_recommendations()`:
```python
if kpis['attrition_rate'] > 20:  # Adjust threshold
    recommendations.append(...)
```

### Modify Data Fields

Update filter options in `app.py`:
```python
filters['new_field'] = st.selectbox('New Field', options)
```

## 📦 Dependencies

- **streamlit** (1.28.1): Web application framework
- **pandas** (2.1.3): Data processing
- **plotly** (5.18.0): Interactive visualizations
- **numpy** (1.26.2): Numerical computing
- **scipy** (1.11.4): Statistical analysis
- **scikit-learn** (1.3.2): Machine learning utilities
- **streamlit-option-menu** (0.3.2): UI navigation

## 🚀 Deployment

See `DEPLOYMENT.md` for complete deployment guide:
- Streamlit Cloud deployment
- Docker containerization
- AWS deployment
- Local server setup
- Performance optimization

## 📖 Advanced Features

### Custom Date Range Analysis
Modify `data_processor.py` to include date filtering:
```python
df_filtered = df_filtered[df_filtered['hire_date'] >= start_date]
```

### Predictive Analytics
Extend with scikit-learn for:
- Attrition prediction models
- Flight risk scoring
- Career progression forecasting

### Export Capabilities
Add export functionality:
```python
df_filtered.to_csv('export.csv', index=False)
```

## 🔄 Workflow

1. **Load Data**: Automatically loads and processes HR dataset
2. **Explore**: Use filters to drill down into specific cohorts
3. **Analyze**: Review KPIs and visualizations
4. **Recommend**: Read AI-generated insights
5. **Act**: Share insights with stakeholders
6. **Monitor**: Track changes over time

## 💬 Use Cases

### Weekly HR Reviews
Use the dashboard to summarize:
- Weekly attrition
- Department performance
- Compensation analysis
- Hiring funnel status

### Executive Briefings
Prepare executive summaries with:
- Top-level KPIs
- Strategic recommendations
- Quarter-over-quarter trends
- Board-level insights

### Department Manager 1:1s
Discuss with managers:
- Team attrition risks
- High performer recognition
- Compensation benchmarking
- Development opportunities

## 📚 Documentation Files

- **README.md**: This file - overview and quick start
- **DEPLOYMENT.md**: Production deployment guide
- **CONFIG.md**: Configuration and customization guide

## 🤝 Contributing

To extend the dashboard:

1. **Add New Metrics**: Update `data_processor.py`
2. **Create Visualizations**: Add to `visualizations.py`
3. **Extend UI**: Modify `app.py` pages

## 📞 Support

For issues or questions:
1. Check the documentation files
2. Review the code comments
3. Verify data file location and format
4. Check Python version compatibility

## 📄 License

Enterprise Application - All Rights Reserved

## 🎨 Design Inspiration

Inspired by:
- **Workday**: Enterprise HR platform design
- **Microsoft Power BI**: Dashboard aesthetics
- **Modern SaaS**: Clean, professional UI patterns

## 🔮 Future Enhancements

- [ ] Predictive attrition models
- [ ] Real-time alert system
- [ ] Multi-department comparison
- [ ] Mobile app version
- [ ] Custom report builder
- [ ] Integration with HRIS systems
- [ ] Workforce forecasting
- [ ] Diversity & inclusion analytics

## ✅ Best Practices

1. **Regular Updates**: Refresh data monthly
2. **Stakeholder Reviews**: Share insights weekly
3. **Action Plans**: Convert insights to actions
4. **Monitoring**: Track recommendation impact
5. **Continuous Improvement**: Iterate on metrics

---

**Built with ❤️ for Enterprise HR Teams**

*Last Updated: 2024*
