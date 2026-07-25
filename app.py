"""
HR Analytics Dashboard - Professional Enterprise Application
Built with Streamlit, Plotly, and Pandas
Inspired by Workday and Microsoft Power BI design language
"""

import streamlit as st
import pandas as pd
import numpy as np
from data_processor import HRDataProcessor
from visualizations import HRVisualizations
import plotly.graph_objects as go
import warnings
warnings.filterwarnings('ignore')


# Page Configuration
st.set_page_config(
    page_title="HR Analytics Dashboard",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for enterprise styling
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #e8eef7 100%);
    }
    .main .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }
    .kpi-card {
        background: linear-gradient(135deg, #0f6cbd 0%, #0d4a7a 100%);
        padding: 18px;
        border-radius: 14px;
        color: white;
        box-shadow: 0 8px 20px rgba(15, 108, 189, 0.2);
        text-align: center;
        margin-bottom: 16px;
        min-height: 120px;
    }
    .kpi-value {
        font-size: 30px;
        font-weight: 700;
        margin: 8px 0;
    }
    .kpi-label {
        font-size: 13px;
        opacity: 0.95;
    }
    h1 {
        color: #103f6e;
        text-align: center;
        margin-bottom: 10px;
        font-size: 40px;
        font-weight: 700;
    }
    h2 {
        color: #0f6cbd;
        border-bottom: 2px solid #dce8f5;
        padding-bottom: 8px;
        margin-top: 24px;
    }
    h3 {
        color: #184e77;
    }
    .recommendation-card {
        background: #ffffff;
        padding: 14px 16px;
        border-left: 4px solid #0f6cbd;
        border-radius: 8px;
        margin-bottom: 10px;
        box-shadow: 0 2px 10px rgba(16, 24, 40, 0.04);
    }
    .recommendation-high { border-left-color: #d13438; }
    .recommendation-medium { border-left-color: #ffb900; }
    .sidebar .block-container { background: #f8fbff; }
    </style>
""", unsafe_allow_html=True)


# Initialize session state
if 'data_processor' not in st.session_state:
    st.session_state.data_processor = None
    st.session_state.df_filtered = None


@st.cache_resource
def load_data():
    """Load and process HR data"""
    try:
        processor = HRDataProcessor('WA_Fn-UseC_-HR-Employee-Attrition.csv')
        return processor
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return None


def create_kpi_metric(title, value, change=None, change_color="green"):
    """Create a KPI metric card"""
    col_structure = f"""
    <div style="
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 12px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
    ">
        <p style="font-size: 14px; opacity: 0.9; margin: 0; margin-bottom: 8px;">{title}</p>
        <p style="font-size: 32px; font-weight: bold; margin: 0;">{value}</p>
        {f'<p style="font-size: 12px; color: {change_color}; margin: 0; margin-top: 8px;">{change}</p>' if change else ''}
    </div>
    """
    return col_structure


def sidebar_filters(processor):
    """Create sidebar filters"""
    with st.sidebar:
        st.markdown("### 🔍 Workforce Filters")
        
        filters = {}
        
        departments = ['All'] + sorted(processor.df['department'].astype(str).unique().tolist())
        filters['department'] = st.selectbox('Department', departments)
        
        genders = ['All'] + sorted(processor.df['gender'].astype(str).unique().tolist())
        filters['gender'] = st.selectbox('Gender', genders)
        
        job_roles = ['All'] + sorted(processor.df['jobrole'].astype(str).unique().tolist())
        filters['job_role'] = st.selectbox('Job Role', job_roles)
        
        business_units = ['All'] + sorted(processor.df['business_unit'].astype(str).unique().tolist())
        filters['business_unit'] = st.selectbox('Business Unit', business_units)
        
        educations = ['All'] + sorted(processor.df['educationfield'].astype(str).unique().tolist())
        filters['education'] = st.selectbox('Education Field', educations)
        
        min_age, max_age = int(processor.df['age'].min()), int(processor.df['age'].max())
        filters['age_range'] = st.slider('Age Range', min_age, max_age, (min_age, max_age))
        
        min_exp, max_exp = int(processor.df['yearsatcompany'].min()), int(processor.df['yearsatcompany'].max())
        filters['experience_range'] = st.slider('Experience Range (Years)', min_exp, max_exp, (min_exp, max_exp))
        
        min_salary, max_salary = int(processor.df['monthlyincome'].min()), int(processor.df['monthlyincome'].max())
        filters['salary_range'] = st.slider('Monthly Income Range ($)', min_salary, max_salary, (min_salary, max_salary))
        
        return filters


def render_kpi_dashboard(processor, df_filtered, kpis):
    """Render KPI dashboard"""
    st.markdown("## 📊 Enterprise KPI Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(create_kpi_metric(
            "Total Employees",
            f"{kpis['total_employees']:,}",
            f"{kpis['active_employees']:,} active"
        ), unsafe_allow_html=True)
    
    with col2:
        st.markdown(create_kpi_metric(
            "Active Employees",
            f"{kpis['active_employees']:,}",
            f"{kpis['retention_rate']:.1f}% retention"
        ), unsafe_allow_html=True)
    
    with col3:
        st.markdown(create_kpi_metric(
            "Attrition Rate",
            f"{kpis['attrition_rate']:.1f}%",
            f"{kpis['attrited_employees']} employees left",
            "red" if kpis['attrition_rate'] > 15 else "green"
        ), unsafe_allow_html=True)
    
    with col4:
        st.markdown(create_kpi_metric(
            "Avg Salary",
            f"${kpis['avg_salary']:,.0f}",
            f"Median: ${kpis['median_salary']:,.0f}"
        ), unsafe_allow_html=True)
    
    col5, col6, col7, col8 = st.columns(4)
    
    with col5:
        st.markdown(create_kpi_metric(
            "Avg Experience",
            f"{kpis['avg_experience']:.1f} years",
            f"Hiring rate: {kpis['hiring_rate']:.1f}%"
        ), unsafe_allow_html=True)
    
    with col6:
        st.markdown(create_kpi_metric(
            "Gender Ratio",
            f"{kpis['gender_ratio']:.2f}:1",
            f"{kpis['male_count']} male | {kpis['female_count']} female"
        ), unsafe_allow_html=True)
    
    with col7:
        overtime_count = int(df_filtered['overtimeflag'].sum()) if 'overtimeflag' in df_filtered.columns else 0
        overtime_pct = (overtime_count / len(df_filtered) * 100) if len(df_filtered) else 0
        st.markdown(create_kpi_metric(
            "Overtime Workers",
            f"{overtime_pct:.1f}%",
            f"{int(overtime_count)} employees"
        ), unsafe_allow_html=True)
    
    with col8:
        high_performers = int((df_filtered['performancerating'] >= 4).sum()) if 'performancerating' in df_filtered.columns else 0
        high_perf_pct = (high_performers / len(df_filtered) * 100) if len(df_filtered) else 0
        st.markdown(create_kpi_metric(
            "High Performers",
            f"{high_perf_pct:.1f}%",
            f"{high_performers} employees"
        ), unsafe_allow_html=True)


def render_attrition_analysis(processor, df_filtered):
    """Render attrition analysis section"""
    st.markdown("## 📉 Attrition Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_trend = HRVisualizations.attrition_trend(df_filtered)
        st.plotly_chart(fig_trend, width='stretch')
    
    with col2:
        fig_dept = HRVisualizations.attrition_by_department(df_filtered)
        st.plotly_chart(fig_dept, width='stretch')
    
    col3, col4 = st.columns(2)
    
    with col3:
        fig_age = HRVisualizations.attrition_by_age_group(df_filtered)
        st.plotly_chart(fig_age, width='stretch')
    
    with col4:
        fig_heatmap = HRVisualizations.department_heatmap(df_filtered)
        st.plotly_chart(fig_heatmap, width='stretch')


def render_workforce_analysis(processor, df_filtered):
    """Render workforce analysis section"""
    st.markdown("## 👥 Workforce Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_pyramid = HRVisualizations.workforce_pyramid(df_filtered)
        st.plotly_chart(fig_pyramid, width='stretch')
    
    with col2:
        fig_experience = HRVisualizations.experience_distribution(df_filtered)
        st.plotly_chart(fig_experience, width='stretch')
    
    st.markdown("### Job Role Distribution")
    fig_roles = HRVisualizations.job_role_distribution(df_filtered)
    st.plotly_chart(fig_roles, width='stretch')


def render_compensation_analysis(processor, df_filtered):
    """Render compensation analysis section"""
    st.markdown("## 💰 Compensation Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_salary = HRVisualizations.salary_distribution(df_filtered)
        st.plotly_chart(fig_salary, width='stretch')
    
    with col2:
        fig_scatter = HRVisualizations.salary_vs_attrition(df_filtered)
        st.plotly_chart(fig_scatter, width='stretch')
    
    # Salary analysis table
    salary_analysis = processor.get_salary_analysis(df_filtered)
    
    st.markdown("### Salary Analysis by Department")
    st.dataframe(
        salary_analysis['by_department'].round(2),
        width='stretch'
    )


def render_performance_analysis(processor, df_filtered):
    """Render performance analysis section"""
    st.markdown("## ⭐ Performance & Work-Life Balance")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_perf = HRVisualizations.performance_distribution(df_filtered)
        st.plotly_chart(fig_perf, width='stretch')
    
    with col2:
        fig_overtime = HRVisualizations.overtime_analysis(df_filtered)
        st.plotly_chart(fig_overtime, width='stretch')


def render_recommendations(processor, df_filtered, kpis):
    """Render recommendations section"""
    st.markdown("## 🎯 Strategic Recommendations")
    
    recommendations = processor.generate_recommendations(df_filtered, kpis)
    
    if recommendations:
        for idx, rec in enumerate(recommendations, 1):
            priority_color = {
                'HIGH': '#d13438',
                'MEDIUM': '#ffb900',
                'LOW': '#107c10'
            }
            
            priority_style = 'recommendation-high' if rec['priority'] == 'HIGH' else 'recommendation-medium'
            
            rec_html = f"""
            <div class="recommendation-card {priority_style}">
                <strong style="color: {priority_color.get(rec['priority'], '#666')}">
                    [{rec['priority']}] {rec['category']}
                </strong>
                <p style="margin: 8px 0; font-size: 14px;">{rec['recommendation']}</p>
                <small style="color: #666;">Impact: {rec['impact']}</small>
            </div>
            """
            st.markdown(rec_html, unsafe_allow_html=True)
    else:
        st.info("No critical recommendations at this time.")


def render_detailed_metrics(processor, df_filtered):
    """Render detailed metrics section"""
    st.markdown("## 📋 Detailed Metrics")
    
    tab1, tab2, tab3 = st.tabs(["Attrition Analysis", "Salary Analysis", "Retention Factors"])
    
    with tab1:
        attrition_analysis = processor.get_attrition_analysis(df_filtered)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### Attrition by Department")
            st.bar_chart(attrition_analysis['by_department'])
        
        with col2:
            st.markdown("### Attrition by Gender")
            st.bar_chart(attrition_analysis['by_gender'])
        
        col3, col4 = st.columns(2)
        
        with col3:
            st.markdown("### Attrition by Tenure")
            st.bar_chart(attrition_analysis['by_tenure'])
        
        with col4:
            st.markdown("### Attrition by Salary Band")
            st.bar_chart(attrition_analysis['by_salary_band'])
    
    with tab2:
        salary_analysis = processor.get_salary_analysis(df_filtered)
        
        st.markdown("### Salary by Job Role (Top 15)")
        st.dataframe(
            salary_analysis['by_job_role'].round(2),
            width='stretch'
        )
    
    with tab3:
        retention_factors = processor.get_retention_factors(df_filtered)
        
        st.markdown("### Factors Affecting Retention (Correlation with Attrition)")
        factors_df = pd.DataFrame(
            list(retention_factors.items()),
            columns=['Factor', 'Correlation Strength']
        ).sort_values('Correlation Strength', ascending=False).head(15)
        
        st.bar_chart(factors_df.set_index('Factor'))


def main():
    """Main application"""
    
    # Header
    st.markdown("""
    <div style="text-align: center; margin-bottom: 30px;">
        <h1>👥 HR Analytics Dashboard</h1>
        <p style="color: #666; font-size: 16px;">
            Enterprise Workforce Intelligence Platform | IBM HR Analytics Dataset
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Load data
    processor = load_data()
    
    if processor is None:
        st.error("Failed to load data. Please ensure the CSV file is in the correct location.")
        return
    
    # Sidebar filters
    filters = sidebar_filters(processor)
    
    # Apply filters
    df_filtered = processor.get_filtered_data(filters)
    
    # Calculate KPIs
    kpis = processor.get_kpis(df_filtered)
    
    # Main navigation
    with st.sidebar:
        st.markdown("---")
        st.markdown("### 📍 Navigation")
        page = st.selectbox(
            "Select Page",
            [
                "Dashboard Overview",
                "Attrition Analysis",
                "Workforce Analysis",
                "Compensation Analysis",
                "Performance Analytics",
                "Detailed Metrics",
                "Data Insights"
            ],
            label_visibility="collapsed"
        )
    
    # Page rendering
    if page == "Dashboard Overview":
        render_kpi_dashboard(processor, df_filtered, kpis)
        render_attrition_analysis(processor, df_filtered)
        render_recommendations(processor, df_filtered, kpis)
    
    elif page == "Attrition Analysis":
        render_attrition_analysis(processor, df_filtered)
        
        st.markdown("## 🔍 Attrition Deep Dive")
        attrition_col = [col for col in processor.df.columns if 'attrition' in col.lower()][0]
        
        col1, col2, col3 = st.columns(3)
        with col1:
            total_attrited = (df_filtered[attrition_col] == 'Yes').sum()
            st.metric("Total Attrited", total_attrited)
        
        with col2:
            attrition_rate = (total_attrited / len(df_filtered) * 100) if len(df_filtered) > 0 else 0
            st.metric("Attrition Rate", f"{attrition_rate:.1f}%")
        
        with col3:
            retention_rate = 100 - attrition_rate
            st.metric("Retention Rate", f"{retention_rate:.1f}%")
        
        render_recommendations(processor, df_filtered, kpis)
    
    elif page == "Workforce Analysis":
        render_workforce_analysis(processor, df_filtered)
    
    elif page == "Compensation Analysis":
        render_compensation_analysis(processor, df_filtered)
    
    elif page == "Performance Analytics":
        render_performance_analysis(processor, df_filtered)
    
    elif page == "Detailed Metrics":
        render_detailed_metrics(processor, df_filtered)
    
    elif page == "Data Insights":
        st.markdown("## 📊 Data Summary")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Records in View", len(df_filtered))
        with col2:
            st.metric("Total Records", len(processor.df))
        with col3:
            st.metric("Columns", len(processor.df.columns))
        
        st.markdown("### Dataset Overview")
        st.dataframe(df_filtered.head(20), width='stretch')
        
        st.markdown("### Statistical Summary")
        st.dataframe(df_filtered.describe(), width='stretch')
        
        st.markdown("### Data Quality")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Missing Values", processor.df.isnull().sum().sum())
        with col2:
            st.metric("Duplicate Rows", processor.df.duplicated().sum())


if __name__ == "__main__":
    main()
