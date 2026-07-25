"""
HR Analytics Visualization Module
Creates interactive Plotly charts for HR analytics dashboard
"""

import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np


class HRVisualizations:
    """Generate professional HR analytics visualizations"""
    
    # Color palette inspired by Workday/PowerBI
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
    
    @staticmethod
    def attrition_trend(df):
        """Attrition trend over tenure"""
        attrition_col = [col for col in df.columns if 'attrition' in col.lower()][0]
        
        data = df.groupby('yearsatcompany').agg({
            attrition_col: lambda x: (x == 'Yes').sum(),
            'employeenumber': 'count'
        }).reset_index()
        data.columns = ['Years at Company', 'Attrited', 'Total']
        data['Attrition Rate'] = (data['Attrited'] / data['Total'] * 100).round(1)
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=data['Years at Company'],
            y=data['Attrition Rate'],
            mode='lines+markers',
            name='Attrition Rate',
            line=dict(color=HRVisualizations.COLOR_DANGER, width=3),
            marker=dict(size=8),
            fill='tozeroy',
            fillcolor='rgba(211, 52, 56, 0.2)'
        ))
        
        fig.update_layout(
            title='Employee Attrition Trend Over Tenure',
            xaxis_title='Years at Company',
            yaxis_title='Attrition Rate (%)',
            template='plotly_white',
            hovermode='x unified',
            height=400
        )
        
        return fig
    
    @staticmethod
    def attrition_by_department(df):
        """Attrition rate by department"""
        attrition_col = [col for col in df.columns if 'attrition' in col.lower()][0]
        
        dept_attrition = df.groupby('department').agg({
            attrition_col: lambda x: (x == 'Yes').sum() / len(x) * 100,
            'employeenumber': 'count'
        }).reset_index()
        dept_attrition.columns = ['Department', 'Attrition Rate', 'Total Employees']
        dept_attrition = dept_attrition.sort_values('Attrition Rate', ascending=True)
        
        fig = go.Figure(go.Bar(
            x=dept_attrition['Attrition Rate'],
            y=dept_attrition['Department'],
            orientation='h',
            marker=dict(
                color=dept_attrition['Attrition Rate'],
                colorscale='RdYlGn_r',
                showscale=False,
                line=dict(color=HRVisualizations.COLOR_DANGER, width=2)
            ),
            text=dept_attrition['Attrition Rate'].apply(lambda x: f'{x:.1f}%'),
            textposition='outside',
            hovertemplate='<b>%{y}</b><br>Attrition Rate: %{x:.1f}%<extra></extra>'
        ))
        
        fig.update_layout(
            title='Attrition Rate by Department',
            xaxis_title='Attrition Rate (%)',
            template='plotly_white',
            height=350,
            showlegend=False
        )
        
        return fig
    
    @staticmethod
    def attrition_by_age_group(df):
        """Attrition distribution by age group"""
        attrition_col = [col for col in df.columns if 'attrition' in col.lower()][0]
        
        age_attrition = df.groupby('age_group').agg({
            attrition_col: lambda x: (x == 'Yes').sum(),
            'employeenumber': 'count'
        }).reset_index()
        age_attrition.columns = ['Age Group', 'Attrited', 'Total']
        age_attrition['Active'] = age_attrition['Total'] - age_attrition['Attrited']
        age_attrition['Attrition Rate'] = (age_attrition['Attrited'] / age_attrition['Total'] * 100).round(1)
        
        fig = make_subplots(
            rows=1, cols=2,
            specs=[[{'type': 'bar'}, {'type': 'bar'}]],
            subplot_titles=('Employee Count by Age Group', 'Attrition Rate by Age Group')
        )
        
        fig.add_trace(
            go.Bar(
                x=age_attrition['Age Group'],
                y=age_attrition['Active'],
                name='Active',
                marker_color=HRVisualizations.COLOR_SECONDARY,
                hovertemplate='<b>%{x}</b><br>Active: %{y}<extra></extra>'
            ),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Bar(
                x=age_attrition['Age Group'],
                y=age_attrition['Attrited'],
                name='Attrited',
                marker_color=HRVisualizations.COLOR_DANGER,
                hovertemplate='<b>%{x}</b><br>Attrited: %{y}<extra></extra>'
            ),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Bar(
                x=age_attrition['Age Group'],
                y=age_attrition['Attrition Rate'],
                name='Attrition Rate',
                marker_color=HRVisualizations.COLOR_WARNING,
                hovertemplate='<b>%{x}</b><br>Attrition: %{y:.1f}%<extra></extra>'
            ),
            row=1, col=2
        )
        
        fig.update_xaxes(title_text='Age Group', row=1, col=1)
        fig.update_xaxes(title_text='Age Group', row=1, col=2)
        fig.update_yaxes(title_text='Count', row=1, col=1)
        fig.update_yaxes(title_text='Attrition Rate (%)', row=1, col=2)
        
        fig.update_layout(height=400, template='plotly_white', hovermode='x unified')
        
        return fig
    
    @staticmethod
    def salary_distribution(df):
        """Salary distribution box plot by department"""
        
        fig = go.Figure()
        
        for dept in sorted(df['department'].unique()):
            dept_data = df[df['department'] == dept]['monthlyincome']
            fig.add_trace(go.Box(
                y=dept_data,
                name=dept,
                boxmean='sd',
                marker_color=HRVisualizations.COLOR_PRIMARY
            ))
        
        fig.update_layout(
            title='Salary Distribution by Department',
            yaxis_title='Monthly Income ($)',
            template='plotly_white',
            height=400,
            showlegend=True
        )
        
        return fig
    
    @staticmethod
    def workforce_pyramid(df):
        """Workforce age and gender pyramid"""
        
        fig = go.Figure()
        
        # Male employees by age group
        male_data = df[df['gender'] == 'Male'].groupby('age_group').size()
        female_data = df[df['gender'] == 'Female'].groupby('age_group').size()
        
        age_groups = sorted(df['age_group'].unique())
        
        fig.add_trace(go.Bar(
            y=age_groups,
            x=[-male_data.get(ag, 0) for ag in age_groups],
            name='Male',
            orientation='h',
            marker_color=HRVisualizations.COLOR_PRIMARY,
            hovertemplate='<b>%{y}</b><br>Male: %{x:.0f}<extra></extra>'
        ))
        
        fig.add_trace(go.Bar(
            y=age_groups,
            x=[female_data.get(ag, 0) for ag in age_groups],
            name='Female',
            orientation='h',
            marker_color=HRVisualizations.COLOR_SECONDARY,
            hovertemplate='<b>%{y}</b><br>Female: %{x:.0f}<extra></extra>'
        ))
        
        fig.update_layout(
            title='Workforce Pyramid (Age & Gender)',
            xaxis_title='Employee Count',
            template='plotly_white',
            height=400,
            barmode='relative',
            hovermode='y unified'
        )
        
        fig.update_xaxes(tickformat=',.0f')
        
        return fig
    
    @staticmethod
    def department_heatmap(df):
        """Department performance heatmap"""
        attrition_col = [col for col in df.columns if 'attrition' in col.lower()][0]
        
        # Create a pivot table for heatmap
        heatmap_data = df.pivot_table(
            index='department',
            columns='age_group',
            values=attrition_col,
            aggfunc=lambda x: (x == 'Yes').sum() / len(x) * 100
        )
        
        fig = go.Figure(data=go.Heatmap(
            z=heatmap_data.values,
            x=heatmap_data.columns,
            y=heatmap_data.index,
            colorscale='RdYlGn_r',
            hovertemplate='Department: %{y}<br>Age Group: %{x}<br>Attrition: %{z:.1f}%<extra></extra>'
        ))
        
        fig.update_layout(
            title='Attrition Rate Heatmap (Department × Age Group)',
            xaxis_title='Age Group',
            yaxis_title='Department',
            height=400,
            template='plotly_white'
        )
        
        return fig
    
    @staticmethod
    def job_role_distribution(df):
        """Top job roles by employee count"""
        attrition_col = [col for col in df.columns if 'attrition' in col.lower()][0]
        
        role_data = df.groupby('jobrole').agg({
            attrition_col: lambda x: (x == 'Yes').sum() / len(x) * 100,
            'employeenumber': 'count'
        }).reset_index()
        role_data.columns = ['Job Role', 'Attrition Rate', 'Count']
        role_data = role_data.sort_values('Count', ascending=True).tail(10)
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=role_data['Count'],
            y=role_data['Job Role'],
            orientation='h',
            marker=dict(
                color=role_data['Attrition Rate'],
                colorscale='RdYlGn_r',
                showscale=True,
                colorbar=dict(title='Attrition %')
            ),
            text=role_data['Count'],
            textposition='outside',
            hovertemplate='<b>%{y}</b><br>Employees: %{x}<br>Attrition: ' + 
                         role_data['Attrition Rate'].apply(lambda x: f'{x:.1f}%').values.tolist() + 
                         '<extra></extra>'
        ))
        
        fig.update_layout(
            title='Top 10 Job Roles by Employee Count',
            xaxis_title='Number of Employees',
            template='plotly_white',
            height=450,
            showlegend=False
        )
        
        return fig
    
    @staticmethod
    def experience_distribution(df):
        """Experience distribution histogram"""
        
        fig = go.Figure()
        
        fig.add_trace(go.Histogram(
            x=df['yearsatcompany'],
            nbinsx=20,
            name='Experience Distribution',
            marker_color=HRVisualizations.COLOR_PRIMARY,
            hovertemplate='Years: %{x}<br>Count: %{y}<extra></extra>'
        ))
        
        fig.update_layout(
            title='Employee Experience Distribution (Years at Company)',
            xaxis_title='Years at Company',
            yaxis_title='Number of Employees',
            template='plotly_white',
            height=400,
            showlegend=False
        )
        
        return fig
    
    @staticmethod
    def overtime_analysis(df):
        """Overtime vs Attrition analysis"""
        attrition_col = [col for col in df.columns if 'attrition' in col.lower()][0]
        
        # Handle both 'overtime' and 'overtimeflag' columns
        if 'overtimeflag' in df.columns:
            overtime_data = df.groupby('overtimeflag').agg({
                attrition_col: lambda x: (x == 'Yes').sum() / len(x) * 100,
                'employeenumber': 'count'
            }).reset_index()
            overtime_data.columns = ['Overtime', 'Attrition Rate', 'Count']
            overtime_data['Overtime Label'] = overtime_data['Overtime'].map({0: 'No Overtime', 1: 'Overtime'})
        else:
            overtime_data = df.groupby('overtime').agg({
                attrition_col: lambda x: (x == 'Yes').sum() / len(x) * 100,
                'employeenumber': 'count'
            }).reset_index()
            overtime_data.columns = ['Overtime', 'Attrition Rate', 'Count']
            overtime_data['Overtime Label'] = overtime_data['Overtime'].map({'Yes': 'Overtime', 'No': 'No Overtime'})
        
        fig = make_subplots(
            rows=1, cols=2,
            specs=[[{'type': 'pie'}, {'type': 'bar'}]],
            subplot_titles=('Employee Distribution', 'Attrition Rate Comparison')
        )
        
        fig.add_trace(
            go.Pie(
                labels=overtime_data['Overtime Label'],
                values=overtime_data['Count'],
                marker=dict(colors=[HRVisualizations.COLOR_SECONDARY, HRVisualizations.COLOR_DANGER]),
                hovertemplate='<b>%{label}</b><br>Count: %{value}<extra></extra>'
            ),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Bar(
                x=overtime_data['Overtime Label'],
                y=overtime_data['Attrition Rate'],
                marker_color=[HRVisualizations.COLOR_SECONDARY, HRVisualizations.COLOR_DANGER],
                text=overtime_data['Attrition Rate'].apply(lambda x: f'{x:.1f}%'),
                textposition='outside',
                hovertemplate='<b>%{x}</b><br>Attrition: %{y:.1f}%<extra></extra>'
            ),
            row=1, col=2
        )
        
        fig.update_yaxes(title_text='Attrition Rate (%)', row=1, col=2)
        fig.update_layout(height=400, template='plotly_white', showlegend=False)
        
        return fig
    
    @staticmethod
    def performance_distribution(df):
        """Performance rating distribution"""
        attrition_col = [col for col in df.columns if 'attrition' in col.lower()][0]
        
        perf_data = df.groupby('performancerating').agg({
            attrition_col: lambda x: (x == 'Yes').sum() / len(x) * 100,
            'employeenumber': 'count'
        }).reset_index()
        perf_data.columns = ['Performance Rating', 'Attrition Rate', 'Count']
        perf_data = perf_data.sort_values('Performance Rating')
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=perf_data['Performance Rating'],
            y=perf_data['Count'],
            name='Employee Count',
            marker_color=HRVisualizations.COLOR_PRIMARY,
            yaxis='y',
            hovertemplate='Rating: %{x}<br>Count: %{y}<extra></extra>'
        ))
        
        fig.add_trace(go.Scatter(
            x=perf_data['Performance Rating'],
            y=perf_data['Attrition Rate'],
            name='Attrition Rate',
            marker_color=HRVisualizations.COLOR_DANGER,
            yaxis='y2',
            mode='lines+markers',
            line=dict(width=3),
            marker=dict(size=8),
            hovertemplate='Rating: %{x}<br>Attrition: %{y:.1f}%<extra></extra>'
        ))
        
        fig.update_layout(
            title='Performance Rating vs Attrition',
            xaxis_title='Performance Rating',
            yaxis_title='Employee Count',
            yaxis2=dict(title='Attrition Rate (%)', overlaying='y', side='right'),
            template='plotly_white',
            height=400,
            hovermode='x unified'
        )
        
        return fig
    
    @staticmethod
    def salary_vs_attrition(df):
        """Scatter plot: Salary vs Attrition"""
        attrition_col = [col for col in df.columns if 'attrition' in col.lower()][0]
        
        df_plot = df.copy()
        df_plot['attrition_int'] = (df_plot[attrition_col] == 'Yes').astype(int)
        
        fig = go.Figure()
        
        for attrition_status, label in [(0, 'Active'), (1, 'Attrited')]:
            data = df_plot[df_plot['attrition_int'] == attrition_status]
            fig.add_trace(go.Scatter(
                x=data['monthlyincome'],
                y=data['age'],
                mode='markers',
                name=label,
                marker=dict(
                    size=8,
                    color=HRVisualizations.COLOR_SECONDARY if attrition_status == 0 else HRVisualizations.COLOR_DANGER,
                    opacity=0.6
                ),
                hovertemplate='Salary: $%{x:.0f}<br>Age: %{y}<extra></extra>'
            ))
        
        fig.update_layout(
            title='Salary vs Age: Employee Status',
            xaxis_title='Monthly Income ($)',
            yaxis_title='Age (Years)',
            template='plotly_white',
            height=400,
            hovermode='closest'
        )
        
        return fig
