"""
HR Analytics Data Processor Module
Handles data cleaning, validation, feature engineering, and metric calculation
"""

import pandas as pd
import numpy as np
from scipy import stats
import warnings
warnings.filterwarnings('ignore')


class HRDataProcessor:
    """Process and analyze HR employee data"""
    
    def __init__(self, filepath):
        """Initialize with CSV filepath"""
        self.df = pd.read_csv(filepath)
        self.original_df = self.df.copy()
        self.process_data()
    
    def process_data(self):
        """Execute all data processing steps"""
        self.clean_data()
        self.validate_data()
        self.feature_engineering()
    
    def clean_data(self):
        """Clean employee records and handle missing values"""
        # Remove duplicates
        initial_count = len(self.df)
        self.df = self.df.drop_duplicates()
        duplicates_removed = initial_count - len(self.df)
        
        # Handle missing values
        missing_before = self.df.isnull().sum().sum()
        
        # Fill numeric columns with median
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if self.df[col].isnull().sum() > 0:
                self.df[col].fillna(self.df[col].median(), inplace=True)
        
        # Fill categorical columns with mode
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            if self.df[col].isnull().sum() > 0:
                self.df[col].fillna(self.df[col].mode()[0], inplace=True)
        
        missing_after = self.df.isnull().sum().sum()
        
        # Standardize column names to lowercase and snake_case
        self.df.columns = self.df.columns.astype(str).str.strip().str.replace(' ', '_').str.lower()
        self.df.columns = self.df.columns.str.replace(r'[^a-z0-9_]+', '', regex=True)
        
        # Create aliases for commonly used columns
        if 'overtime' in self.df.columns:
            self.df['overtimeflag'] = (self.df['overtime'].astype(str).str.lower() == 'yes').astype(int)
        if 'worklifebalance' in self.df.columns:
            self.df['worklifebalance'] = self.df['worklifebalance']
        if 'monthlyincome' not in self.df.columns and 'monthlysalary' in self.df.columns:
            self.df['monthlyincome'] = self.df['monthlysalary']
        
        # Create a business unit field for enterprise filtering
        if 'business_unit' not in self.df.columns:
            dept_mapping = {
                'research & development': 'R&D',
                'sales': 'Commercial',
                'human resources': 'People',
                'executive office': 'Leadership',
                'manufacturing': 'Operations'
            }
            self.df['business_unit'] = self.df['department'].astype(str).str.strip().str.lower().map(dept_mapping)
            self.df['business_unit'] = self.df['business_unit'].fillna('Corporate')
        
        print(f"Data Cleaning Summary:")
        print(f"  - Duplicates removed: {duplicates_removed}")
        print(f"  - Missing values before: {missing_before}, after: {missing_after}")
        print(f"  - Final records: {len(self.df)}")
    
    def validate_data(self):
        """Validate HR metrics and data integrity"""
        validations = {
            'Total Records': len(self.df),
            'Columns': len(self.df.columns),
            'Missing Values': self.df.isnull().sum().sum(),
            'Duplicate Rows': self.df.duplicated().sum(),
        }
        
        # Validate key columns exist
        expected_cols = ['attrition', 'age', 'monthlyincome', 'department', 'jobrole', 'gender', 'educationfield']
        for col in expected_cols:
            if col.lower() not in [c.lower() for c in self.df.columns]:
                print(f"Warning: Expected column '{col}' not found")
        
        return validations
    
    def feature_engineering(self):
        """Create new features for advanced analysis"""
        
        # Salary band
        self.df['salary_band'] = pd.cut(
            self.df['monthlyincome'],
            bins=[0, 2500, 5000, 7500, 10000, 20000],
            labels=['Entry', 'Junior', 'Mid', 'Senior', 'Executive']
        )
        
        # Age group
        self.df['age_group'] = pd.cut(
            self.df['age'],
            bins=[0, 25, 35, 45, 55, 100],
            labels=['18-25', '26-35', '36-45', '46-55', '55+']
        )
        
        # Experience level
        self.df['experience_level'] = pd.cut(
            self.df['yearsatcompany'],
            bins=[-1, 1, 3, 5, 10, 100],
            labels=['0-1 years', '1-3 years', '3-5 years', '5-10 years', '10+ years']
        )
        
        # Tenure category
        self.df['tenure_category'] = pd.cut(
            self.df['yearsatcompany'],
            bins=[-1, 0.5, 2, 5, 100],
            labels=['Fresh', 'Junior', 'Mid', 'Senior']
        )
        
        # Work-life balance score (inverted if needed)
        if 'worklifebalance' in self.df.columns:
            self.df['worklife_score'] = self.df['worklifebalance']
        
        # High performer indicator
        if 'performancerating' in self.df.columns:
            self.df['is_high_performer'] = self.df['performancerating'] >= 3
        
        # Overtime flag
        if 'overtimeflag' in self.df.columns:
            self.df['is_overtime'] = self.df['overtimeflag'] == 1
        elif 'overtime' in self.df.columns:
            self.df['is_overtime'] = self.df['overtime'] == 'Yes'
        
        return self.df
    
    def get_kpis(self, df=None):
        """Calculate key performance indicators"""
        data = self.df if df is None else df
        attrition_col = [col for col in data.columns if 'attrition' in col.lower()][0]
        salary_col = 'monthlyincome'
        age_col = 'age'
        experience_col = 'yearsatcompany' if 'yearsatcompany' in data.columns else 'totalworkingyears'
        
        total_employees = len(data)
        active_employees = len(data[data[attrition_col] == 'No']) if total_employees else 0
        attrited_employees = len(data[data[attrition_col] == 'Yes']) if total_employees else 0
        
        kpis = {
            'total_employees': total_employees,
            'active_employees': active_employees,
            'attrited_employees': attrited_employees,
            'attrition_rate': (attrited_employees / total_employees * 100) if total_employees else 0,
            'retention_rate': (active_employees / total_employees * 100) if total_employees else 0,
            'avg_salary': data[salary_col].mean() if total_employees else 0,
            'median_salary': data[salary_col].median() if total_employees else 0,
            'avg_age': data[age_col].mean() if total_employees else 0,
            'avg_experience': data[experience_col].mean() if total_employees else 0,
            'male_count': len(data[data['gender'].astype(str).str.lower() == 'male']) if 'gender' in data.columns else 0,
            'female_count': len(data[data['gender'].astype(str).str.lower() == 'female']) if 'gender' in data.columns else 0,
            'hiring_rate': (len(data[data[experience_col] <= 1]) / total_employees * 100) if total_employees else 0,
        }
        
        kpis['male_pct'] = (kpis['male_count'] / total_employees * 100) if total_employees else 0
        kpis['female_pct'] = (kpis['female_count'] / total_employees * 100) if total_employees else 0
        kpis['gender_ratio'] = (kpis['male_count'] / kpis['female_count']) if kpis['female_count'] else kpis['male_count']
        
        return kpis
    
    def get_filtered_data(self, filters):
        """Apply filters to dataframe"""
        df_filtered = self.df.copy()
        
        if filters.get('department') and filters['department'] != 'All':
            df_filtered = df_filtered[df_filtered['department'] == filters['department']]
        
        if filters.get('gender') and filters['gender'] != 'All':
            df_filtered = df_filtered[df_filtered['gender'] == filters['gender']]
        
        if filters.get('job_role') and filters['job_role'] != 'All':
            df_filtered = df_filtered[df_filtered['jobrole'] == filters['job_role']]
        
        if filters.get('business_unit') and filters['business_unit'] != 'All':
            df_filtered = df_filtered[df_filtered['business_unit'] == filters['business_unit']]
        
        if filters.get('age_range'):
            age_min, age_max = filters['age_range']
            df_filtered = df_filtered[(df_filtered['age'] >= age_min) & (df_filtered['age'] <= age_max)]
        
        if filters.get('experience_range'):
            exp_min, exp_max = filters['experience_range']
            df_filtered = df_filtered[(df_filtered['yearsatcompany'] >= exp_min) & (df_filtered['yearsatcompany'] <= exp_max)]
        
        if filters.get('education') and filters['education'] != 'All':
            df_filtered = df_filtered[df_filtered['educationfield'] == filters['education']]
        
        if filters.get('salary_range'):
            salary_min, salary_max = filters['salary_range']
            df_filtered = df_filtered[(df_filtered['monthlyincome'] >= salary_min) & 
                                     (df_filtered['monthlyincome'] <= salary_max)]
        
        return df_filtered
    
    def get_attrition_analysis(self, df_filtered):
        """Analyze attrition patterns"""
        attrition_col = [col for col in self.df.columns if 'attrition' in col.lower()][0]
        
        analysis = {
            'by_department': df_filtered.groupby('department')[attrition_col].apply(
                lambda x: (x == 'Yes').sum() / len(x) * 100
            ).sort_values(ascending=False),
            'by_age_group': df_filtered.groupby('age_group')[attrition_col].apply(
                lambda x: (x == 'Yes').sum() / len(x) * 100
            ),
            'by_gender': df_filtered.groupby('gender')[attrition_col].apply(
                lambda x: (x == 'Yes').sum() / len(x) * 100
            ),
            'by_job_role': df_filtered.groupby('jobrole')[attrition_col].apply(
                lambda x: (x == 'Yes').sum() / len(x) * 100
            ).sort_values(ascending=False).head(10),
            'by_salary_band': df_filtered.groupby('salary_band')[attrition_col].apply(
                lambda x: (x == 'Yes').sum() / len(x) * 100
            ),
            'by_tenure': df_filtered.groupby('tenure_category')[attrition_col].apply(
                lambda x: (x == 'Yes').sum() / len(x) * 100
            ),
        }
        
        return analysis
    
    def get_salary_analysis(self, df_filtered):
        """Analyze salary distribution"""
        analysis = {
            'by_department': df_filtered.groupby('department')['monthlyincome'].agg(['mean', 'median', 'std', 'count']),
            'by_job_role': df_filtered.groupby('jobrole')['monthlyincome'].agg(['mean', 'median', 'count']).sort_values('mean', ascending=False),
            'by_age_group': df_filtered.groupby('age_group')['monthlyincome'].agg(['mean', 'median']),
            'by_gender': df_filtered.groupby('gender')['monthlyincome'].agg(['mean', 'median']),
        }
        
        return analysis
    
    def get_retention_factors(self, df_filtered):
        """Identify factors affecting retention"""
        attrition_col = [col for col in self.df.columns if 'attrition' in col.lower()][0]
        
        # Correlation analysis for numeric columns
        numeric_cols = df_filtered.select_dtypes(include=[np.number]).columns
        correlation_scores = {}
        
        for col in numeric_cols:
            if col not in ['employeenumber', 'employeecount']:
                try:
                    attrition_binary = (df_filtered[attrition_col] == 'Yes').astype(int)
                    corr = df_filtered[col].corr(attrition_binary)
                    correlation_scores[col] = abs(corr)
                except:
                    pass
        
        sorted_factors = dict(sorted(correlation_scores.items(), key=lambda x: x[1], reverse=True))
        
        return sorted_factors
    
    def generate_recommendations(self, df_filtered, kpis):
        """Generate HR recommendations based on analysis"""
        attrition_col = [col for col in self.df.columns if 'attrition' in col.lower()][0]
        recommendations = []
        
        # Attrition rate recommendations
        if kpis['attrition_rate'] > 20:
            recommendations.append({
                'priority': 'HIGH',
                'category': 'Attrition Management',
                'recommendation': f"High attrition rate ({kpis['attrition_rate']:.1f}%). Implement retention programs and exit interviews.",
                'impact': 'Reduce attrition by 5-10%'
            })
        
        # Overtime analysis
        overtime_attrition = df_filtered[df_filtered['overtimeflag'] == 1][attrition_col].apply(lambda x: x == 'Yes').mean() * 100
        if overtime_attrition > kpis['attrition_rate'] + 10:
            recommendations.append({
                'priority': 'HIGH',
                'category': 'Work-Life Balance',
                'recommendation': f"Overtime employees have {overtime_attrition:.1f}% attrition. Review workload distribution.",
                'impact': 'Improve work-life balance'
            })
        
        # Salary analysis
        low_salary_attrition = df_filtered[df_filtered['monthlyincome'] < df_filtered['monthlyincome'].quantile(0.25)][attrition_col].apply(lambda x: x == 'Yes').mean() * 100
        if low_salary_attrition > kpis['attrition_rate'] + 15:
            recommendations.append({
                'priority': 'HIGH',
                'category': 'Compensation',
                'recommendation': 'Lower salary band has significantly higher attrition. Consider salary adjustments.',
                'impact': 'Reduce attrition in lower salary bands'
            })
        
        # Experience analysis
        fresh_emp = df_filtered[df_filtered['yearsatcompany'] <= 1]
        if len(fresh_emp) > 0:
            fresh_attrition = (fresh_emp[attrition_col] == 'Yes').sum() / len(fresh_emp) * 100
            if fresh_attrition > kpis['attrition_rate'] + 20:
                recommendations.append({
                    'priority': 'HIGH',
                    'category': 'Onboarding',
                    'recommendation': 'High early-career attrition detected. Strengthen onboarding and mentorship programs.',
                    'impact': 'Improve first-year retention'
                })
        
        # Department-specific insights
        dept_attrition = df_filtered.groupby('department')[attrition_col].apply(lambda x: (x == 'Yes').sum() / len(x) * 100)
        high_attrition_dept = dept_attrition[dept_attrition > kpis['attrition_rate'] + 10]
        
        if len(high_attrition_dept) > 0:
            for dept, rate in high_attrition_dept.items():
                recommendations.append({
                    'priority': 'MEDIUM',
                    'category': 'Department Focus',
                    'recommendation': f"{dept} department has {rate:.1f}% attrition. Investigate specific issues.",
                    'impact': 'Address department-specific challenges'
                })
        
        return recommendations[:10]  # Return top 10 recommendations
