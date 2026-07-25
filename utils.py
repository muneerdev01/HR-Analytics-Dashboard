"""
Utility Functions for HR Analytics Dashboard
Helper functions for common operations, formatting, and validation
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json


class FormatUtils:
    """Formatting utilities for display"""
    
    @staticmethod
    def format_currency(value):
        """Format number as currency"""
        if pd.isna(value):
            return "$0"
        return f"${value:,.0f}"
    
    @staticmethod
    def format_percentage(value, decimal_places=1):
        """Format number as percentage"""
        if pd.isna(value):
            return "0%"
        return f"{value:.{decimal_places}f}%"
    
    @staticmethod
    def format_number(value, decimal_places=0):
        """Format number with thousands separator"""
        if pd.isna(value):
            return "0"
        if decimal_places == 0:
            return f"{value:,.0f}"
        return f"{value:,.{decimal_places}f}"
    
    @staticmethod
    def format_trend(current, previous):
        """Format trend indicator"""
        if pd.isna(previous) or previous == 0:
            return "→"
        
        change = ((current - previous) / previous) * 100
        
        if change > 5:
            return f"↑ {change:.1f}%"
        elif change < -5:
            return f"↓ {abs(change):.1f}%"
        else:
            return "→"
    
    @staticmethod
    def format_date(date_obj, format_str="%b %d, %Y"):
        """Format datetime object"""
        if isinstance(date_obj, str):
            return date_obj
        return date_obj.strftime(format_str)


class ValidationUtils:
    """Data validation utilities"""
    
    @staticmethod
    def validate_numeric(value, min_val=None, max_val=None):
        """Validate numeric value"""
        try:
            num = float(value)
            if min_val is not None and num < min_val:
                return False
            if max_val is not None and num > max_val:
                return False
            return True
        except (ValueError, TypeError):
            return False
    
    @staticmethod
    def validate_email(email):
        """Validate email address"""
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_dataframe(df, required_columns=None):
        """Validate dataframe structure"""
        if not isinstance(df, pd.DataFrame):
            return False, "Not a DataFrame"
        
        if df.empty:
            return False, "DataFrame is empty"
        
        if required_columns:
            missing_cols = [col for col in required_columns 
                          if col not in df.columns]
            if missing_cols:
                return False, f"Missing columns: {missing_cols}"
        
        return True, "Valid"
    
    @staticmethod
    def detect_outliers(series, method='iqr', threshold=1.5):
        """Detect outliers using IQR or Z-score"""
        if method == 'iqr':
            Q1 = series.quantile(0.25)
            Q3 = series.quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - threshold * IQR
            upper_bound = Q3 + threshold * IQR
            return (series < lower_bound) | (series > upper_bound)
        
        elif method == 'zscore':
            from scipy import stats
            z_scores = np.abs(stats.zscore(series.dropna()))
            return z_scores > threshold


class StatisticalUtils:
    """Statistical analysis utilities"""
    
    @staticmethod
    def calculate_correlation(df, col1, col2):
        """Calculate correlation between two columns"""
        return df[col1].corr(df[col2])
    
    @staticmethod
    def calculate_percentile(series, percentile):
        """Calculate percentile"""
        return series.quantile(percentile / 100)
    
    @staticmethod
    def calculate_confidence_interval(series, confidence=0.95):
        """Calculate confidence interval"""
        from scipy import stats
        mean = series.mean()
        se = stats.sem(series)
        ci = se * stats.t.ppf((1 + confidence) / 2, len(series) - 1)
        return mean - ci, mean + ci
    
    @staticmethod
    def perform_ttest(group1, group2):
        """Perform independent t-test"""
        from scipy import stats
        t_stat, p_value = stats.ttest_ind(group1, group2)
        return {
            't_statistic': t_stat,
            'p_value': p_value,
            'significant': p_value < 0.05
        }
    
    @staticmethod
    def calculate_retention_cohort(df, date_col, employee_col):
        """Calculate retention cohort analysis"""
        cohort = df.groupby([pd.Grouper(key=date_col, freq='M'), employee_col]).size().unstack()
        return cohort.div(cohort.iloc[0], axis=1) * 100


class ExportUtils:
    """Export and reporting utilities"""
    
    @staticmethod
    def export_to_json(df, filepath):
        """Export dataframe to JSON"""
        df.to_json(filepath, orient='records', indent=2)
        return filepath
    
    @staticmethod
    def export_to_excel(dfs_dict, filepath):
        """Export multiple dataframes to Excel sheets"""
        with pd.ExcelWriter(filepath) as writer:
            for sheet_name, df in dfs_dict.items():
                df.to_excel(writer, sheet_name=sheet_name, index=False)
        return filepath
    
    @staticmethod
    def generate_report_summary(kpis, metrics):
        """Generate text summary report"""
        report = f"""
        HR ANALYTICS REPORT SUMMARY
        ==========================
        
        Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
        
        KEY METRICS
        -----------
        Total Employees: {kpis.get('total_employees', 'N/A')}
        Active Employees: {kpis.get('active_employees', 'N/A')}
        Attrition Rate: {kpis.get('attrition_rate', 'N/A'):.1f}%
        Retention Rate: {kpis.get('retention_rate', 'N/A'):.1f}%
        Average Salary: ${kpis.get('avg_salary', 'N/A'):,.0f}
        Average Age: {kpis.get('avg_age', 'N/A'):.1f} years
        
        WORKFORCE COMPOSITION
        --------------------
        Male: {kpis.get('male_pct', 'N/A'):.1f}%
        Female: {kpis.get('female_pct', 'N/A'):.1f}%
        
        INSIGHTS
        --------
        {chr(10).join([f"• {metric}" for metric in metrics[:5]])}
        
        Report generated automatically by HR Analytics Dashboard
        """
        return report


class CacheUtils:
    """Caching utilities"""
    
    @staticmethod
    def get_cache_key(filters):
        """Generate cache key from filters"""
        return hash(tuple(sorted(filters.items())))
    
    @staticmethod
    def is_cache_valid(timestamp, ttl_seconds=3600):
        """Check if cache is still valid"""
        elapsed = (datetime.now() - timestamp).total_seconds()
        return elapsed < ttl_seconds


class AlertUtils:
    """Alert and notification utilities"""
    
    @staticmethod
    def create_alert(alert_type, message, value=None, threshold=None):
        """Create alert object"""
        return {
            'type': alert_type,  # 'warning', 'critical', 'info'
            'message': message,
            'value': value,
            'threshold': threshold,
            'timestamp': datetime.now(),
            'acknowledged': False
        }
    
    @staticmethod
    def check_thresholds(kpis, thresholds):
        """Check KPIs against thresholds and generate alerts"""
        alerts = []
        
        if kpis['attrition_rate'] > thresholds.get('attrition_critical', 20):
            alerts.append(AlertUtils.create_alert(
                'critical',
                'Critical attrition rate detected',
                kpis['attrition_rate'],
                thresholds.get('attrition_critical')
            ))
        elif kpis['attrition_rate'] > thresholds.get('attrition_warning', 15):
            alerts.append(AlertUtils.create_alert(
                'warning',
                'High attrition rate',
                kpis['attrition_rate'],
                thresholds.get('attrition_warning')
            ))
        
        return alerts


class DateUtils:
    """Date and time utilities"""
    
    @staticmethod
    def get_date_range(period='month'):
        """Get date range for period"""
        today = datetime.now().date()
        
        if period == 'week':
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)
        
        elif period == 'month':
            start = today.replace(day=1)
            next_month = start + timedelta(days=32)
            end = next_month.replace(day=1) - timedelta(days=1)
        
        elif period == 'quarter':
            quarter = (today.month - 1) // 3
            start = today.replace(month=quarter * 3 + 1, day=1)
            end = start + timedelta(days=90) - timedelta(days=1)
        
        elif period == 'year':
            start = today.replace(month=1, day=1)
            end = today.replace(month=12, day=31)
        
        else:
            start = today
            end = today
        
        return start, end
    
    @staticmethod
    def get_business_days(start_date, end_date):
        """Get number of business days between dates"""
        return len(pd.bdate_range(start=start_date, end=end_date))
    
    @staticmethod
    def get_quarter_label(date_obj):
        """Get quarter label (e.g., Q1 2024)"""
        quarter = (date_obj.month - 1) // 3 + 1
        return f"Q{quarter} {date_obj.year}"


class DataCleaningUtils:
    """Data cleaning utilities"""
    
    @staticmethod
    def handle_missing_values(df, strategy='mean'):
        """Handle missing values"""
        df_clean = df.copy()
        
        for col in df_clean.columns:
            if df_clean[col].isnull().sum() > 0:
                if strategy == 'mean' and pd.api.types.is_numeric_dtype(df_clean[col]):
                    df_clean[col].fillna(df_clean[col].mean(), inplace=True)
                elif strategy == 'median' and pd.api.types.is_numeric_dtype(df_clean[col]):
                    df_clean[col].fillna(df_clean[col].median(), inplace=True)
                elif strategy == 'mode':
                    df_clean[col].fillna(df_clean[col].mode()[0], inplace=True)
                elif strategy == 'forward_fill':
                    df_clean[col].fillna(method='ffill', inplace=True)
        
        return df_clean
    
    @staticmethod
    def standardize_column_names(df):
        """Standardize column names"""
        df.columns = (df.columns
                     .str.strip()
                     .str.lower()
                     .str.replace(' ', '_')
                     .str.replace('[^a-z0-9_]', '', regex=True))
        return df
    
    @staticmethod
    def remove_duplicates(df, subset=None):
        """Remove duplicate rows"""
        return df.drop_duplicates(subset=subset, keep='first')
    
    @staticmethod
    def remove_outliers(df, columns, method='iqr', threshold=1.5):
        """Remove outliers from dataframe"""
        df_clean = df.copy()
        
        for col in columns:
            outlier_mask = ValidationUtils.detect_outliers(
                df_clean[col], method=method, threshold=threshold
            )
            df_clean = df_clean[~outlier_mask]
        
        return df_clean


class ComparisonUtils:
    """Comparison and benchmarking utilities"""
    
    @staticmethod
    def calculate_variance(actual, target):
        """Calculate variance from target"""
        if target == 0:
            return np.inf if actual != 0 else 0
        return ((actual - target) / target) * 100
    
    @staticmethod
    def calculate_index(value, base_value, scale=100):
        """Calculate index (e.g., base 100)"""
        if base_value == 0:
            return 0
        return (value / base_value) * scale
    
    @staticmethod
    def rank_items(df, column, ascending=False):
        """Rank items by column"""
        df_ranked = df.copy()
        df_ranked['rank'] = df_ranked[column].rank(ascending=ascending, method='min')
        return df_ranked


# Example usage
if __name__ == "__main__":
    # Test formatting
    print(FormatUtils.format_currency(1500))  # $1,500
    print(FormatUtils.format_percentage(16.1))  # 16.1%
    print(FormatUtils.format_number(1470))  # 1,470
    
    # Test validation
    print(ValidationUtils.validate_numeric(100, min_val=0, max_val=200))  # True
    print(ValidationUtils.validate_email("user@example.com"))  # True
    
    # Test date utilities
    start, end = DateUtils.get_date_range('month')
    print(f"Month range: {start} to {end}")
