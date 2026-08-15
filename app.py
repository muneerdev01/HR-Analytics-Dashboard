"""
HR Analytics Dashboard
Premium Light/Dark Theme
Built with Streamlit + Pandas + Plotly
"""

import streamlit as st
import pandas as pd
import numpy as np
from data_processor import HRDataProcessor
from visualizations import HRVisualizations
import plotly.graph_objects as go
import warnings

warnings.filterwarnings("ignore")


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="HR Analytics Dashboard",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# SESSION STATE
# ============================================================

if "theme" not in st.session_state:
    st.session_state.theme = "light"

if "data_processor" not in st.session_state:
    st.session_state.data_processor = None

if "df_filtered" not in st.session_state:
    st.session_state.df_filtered = None


# ============================================================
# THEME
# ============================================================

THEMES = {
    "light": {
        "app_bg": "#F6F8FC",
        "sidebar_bg": "#FFFFFF",
        "card_bg": "#FFFFFF",
        "card_border": "#E2E8F0",
        "text": "#0F172A",
        "muted": "#475569",
        "primary": "#2563EB",
        "primary_dark": "#1D4ED8",
        "secondary": "#7C3AED",
        "success": "#059669",
        "danger": "#DC2626",
        "warning": "#D97706",
        "chart_bg": "#FFFFFF",
        "grid": "#E2E8F0",
        "input_bg": "#FFFFFF",
        "shadow": "rgba(15, 23, 42, 0.08)",
    },
    "dark": {
        "app_bg": "#0B1220",
        "sidebar_bg": "#111827",
        "card_bg": "#111B2E",
        "card_border": "#334155",
        "text": "#F8FAFC",
        "muted": "#CBD5E1",
        "primary": "#60A5FA",
        "primary_dark": "#3B82F6",
        "secondary": "#A78BFA",
        "success": "#34D399",
        "danger": "#FB7185",
        "warning": "#FBBF24",
        "chart_bg": "#111827",
        "grid": "#293548",
        "input_bg": "#172033",
        "shadow": "rgba(0, 0, 0, 0.35)",
    },
}

theme = THEMES[st.session_state.theme]


# ============================================================
# THEME TOGGLE
# ============================================================

with st.sidebar:
    st.markdown(
        f"""
        <div class="theme-box">
            <div class="theme-title">Appearance</div>
            <div class="theme-subtitle">
                Switch dashboard theme
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    dark_mode = st.toggle(
        "🌙 Dark mode",
        value=st.session_state.theme == "dark",
        key="dark_mode_toggle",
    )

    new_theme = "dark" if dark_mode else "light"

    if new_theme != st.session_state.theme:
        st.session_state.theme = new_theme
        st.rerun()


# ============================================================
# GLOBAL CSS
# ============================================================

st.markdown(
    f"""
    <style>

    /* ========================================================
       GLOBAL
       ======================================================== */

    .stApp {{
        background:
            radial-gradient(
                circle at top right,
                rgba(37, 99, 235, 0.08),
                transparent 35%
            ),
            {theme["app_bg"]};
        color: {theme["text"]};
    }}

    .main .block-container {{
        max-width: 1600px;
        padding-top: 1.2rem;
        padding-bottom: 3rem;
        padding-left: 2rem;
        padding-right: 2rem;
    }}

    /* ========================================================
       SIDEBAR
       ======================================================== */

    section[data-testid="stSidebar"] {{
        background: {theme["sidebar_bg"]};
        border-right: 1px solid {theme["card_border"]};
    }}

    section[data-testid="stSidebar"] > div {{
        background: {theme["sidebar_bg"]};
    }}

    .sidebar-brand {{
        background:
            linear-gradient(
                135deg,
                {theme["primary_dark"]},
                {theme["secondary"]}
            );
        border-radius: 18px;
        padding: 20px;
        margin-bottom: 22px;
        color: white;
        box-shadow: 0 12px 28px {theme["shadow"]};
    }}

    .sidebar-brand-title {{
        font-size: 20px;
        font-weight: 800;
        margin-bottom: 6px;
    }}

    .sidebar-brand-subtitle {{
        font-size: 12px;
        color: rgba(255,255,255,0.78);
    }}

    .theme-box {{
        background: {theme["card_bg"]};
        border: 1px solid {theme["card_border"]};
        border-radius: 14px;
        padding: 13px 15px;
        margin-bottom: 10px;
    }}

    .theme-title {{
        color: {theme["text"]};
        font-weight: 700;
        font-size: 14px;
    }}

    .theme-subtitle {{
        color: {theme["muted"]};
        font-size: 11px;
        margin-top: 3px;
    }}

    /* ========================================================
       TEXT
       ======================================================== */

    h1, h2, h3, h4 {{
        color: {theme["text"]} !important;
    }}

    p, label, span {{
        color: inherit;
    }}

    .section-title {{
        color: {theme["text"]};
        font-size: 25px;
        font-weight: 800;
        margin-top: 28px;
        margin-bottom: 14px;
        padding-bottom: 10px;
        border-bottom: 1px solid {theme["card_border"]};
    }}

    .section-subtitle {{
        color: {theme["muted"]};
        font-size: 13px;
        margin-top: -8px;
        margin-bottom: 18px;
    }}

    /* ========================================================
       HERO HEADER
       ======================================================== */

    .hero {{
        background:
            linear-gradient(
                135deg,
                {theme["card_bg"]},
                {theme["app_bg"]}
            );
        border: 1px solid {theme["card_border"]};
        border-radius: 22px;
        padding: 30px 32px;
        margin-bottom: 24px;
        box-shadow: 0 12px 32px {theme["shadow"]};
    }}

    .hero-kicker {{
        color: {theme["primary"]};
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 2px;
        text-transform: uppercase;
    }}

    .hero-title {{
        color: {theme["text"]};
        font-size: 38px;
        font-weight: 900;
        margin: 7px 0;
    }}

    .hero-description {{
        color: {theme["muted"]};
        font-size: 15px;
        line-height: 1.6;
        max-width: 900px;
    }}

    .live-badge {{
        display: inline-block;
        background: rgba(16, 185, 129, 0.12);
        color: {theme["success"]};
        border: 1px solid rgba(16, 185, 129, 0.35);
        padding: 8px 14px;
        border-radius: 999px;
        font-size: 12px;
        font-weight: 700;
    }}

    /* ========================================================
       KPI CARDS
       ======================================================== */

    .kpi-card {{
        background: linear-gradient(145deg, {theme["card_bg"]}, {theme["app_bg"]});
        border: 1px solid {theme["card_border"]};
        border-radius: 18px;
        padding: 19px;
        min-height: 145px;
        margin-bottom: 16px;
        box-shadow: 0 8px 24px {theme["shadow"]};
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }}

    .kpi-card:hover {{
        transform: translateY(-3px);
        box-shadow: 0 14px 30px {theme["shadow"]};
    }}

    .kpi-top {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 10px;
    }}

    .kpi-icon {{
        width: 40px;
        height: 40px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 12px;
        background: rgba(37, 99, 235, 0.12);
        font-size: 19px;
    }}

    .kpi-label {{
        color: {theme["muted"]};
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 0.8px;
        text-transform: uppercase;
        margin-top: 14px;
    }}

    .kpi-value {{
        color: {theme["text"]};
        font-size: 30px;
        font-weight: 900;
        margin-top: 4px;
        line-height: 1.1;
    }}

    .kpi-change {{
        display: inline-block;
        margin-top: 10px;
        padding: 4px 8px;
        border-radius: 999px;
        font-size: 11px;
        font-weight: 700;
    }}

    .change-positive {{
        background: rgba(16,185,129,0.12);
        color: {theme["success"]};
    }}

    .change-negative {{
        background: rgba(239,68,68,0.12);
        color: {theme["danger"]};
    }}

    .change-neutral {{
        background: rgba(100,116,139,0.12);
        color: {theme["muted"]};
    }}

    /* ========================================================
       REVENUE / RISK CARD
       ======================================================== */

    .risk-card {{
        background:
            linear-gradient(
                135deg,
                rgba(239,68,68,0.12),
                {theme["card_bg"]}
            );
        border: 1px solid rgba(239,68,68,0.35);
        border-radius: 18px;
        padding: 20px;
        min-height: 145px;
        margin-bottom: 16px;
    }}

    .risk-label {{
        color: {theme["danger"]};
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1px;
        text-transform: uppercase;
    }}

    .risk-value {{
        color: {theme["text"]};
        font-size: 30px;
        font-weight: 900;
        margin-top: 8px;
    }}

    /* ========================================================
       RECOMMENDATIONS
       ======================================================== */

    .recommendation-card {{
        background: {theme["card_bg"]};
        color: {theme["text"]};
        padding: 17px 19px;
        border: 1px solid {theme["card_border"]};
        border-left: 5px solid {theme["primary"]};
        border-radius: 12px;
        margin-bottom: 12px;
        box-shadow: 0 5px 16px {theme["shadow"]};
    }}

    .recommendation-high {{
        border-left-color: {theme["danger"]};
    }}

    .recommendation-medium {{
        border-left-color: {theme["warning"]};
    }}

    .recommendation-low {{
        border-left-color: {theme["success"]};
    }}

    /* ========================================================
       STREAMLIT INPUTS
       ======================================================== */

    div[data-baseweb="select"] > div {{
        background: {theme["input_bg"]};
        border-color: {theme["card_border"]};
        color: {theme["text"]};
    }}

    div[data-testid="stSelectbox"] label,
    div[data-testid="stSlider"] label {{
        color: {theme["muted"]} !important;
        font-weight: 600;
    }}

    /* ========================================================
       DATAFRAME
       ======================================================== */

    div[data-testid="stDataFrame"] {{
        border: 1px solid {theme["card_border"]};
        border-radius: 12px;
        overflow: hidden;
    }}

    /* ========================================================
       BUTTONS
       ======================================================== */

    .stDownloadButton button {{
        border-radius: 10px;
        border: 1px solid {theme["card_border"]};
    }}

    /* ========================================================
       ACCESSIBILITY + HIGH CONTRAST CONTROLS
       ======================================================== */

    html, body, [data-testid="stAppViewContainer"] {{
        color: {theme["text"]};
    }}

    [data-testid="stMarkdownContainer"],
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    [data-testid="stMarkdownContainer"] strong,
    [data-testid="stMarkdownContainer"] small {{
        color: {theme["text"]};
    }}

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] .stCaption {{
        color: {theme["text"]} !important;
    }}

    /* Selectboxes: readable text in both themes */
    div[data-baseweb="select"] > div,
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] input {{
        color: {theme["text"]} !important;
        -webkit-text-fill-color: {theme["text"]} !important;
    }}

    div[data-baseweb="select"] > div {{
        background: {theme["input_bg"]} !important;
        border: 1px solid {theme["card_border"]} !important;
        box-shadow: 0 2px 8px {theme["shadow"]};
    }}

    /* Dropdown/popover content */
    [data-baseweb="popover"],
    [data-baseweb="menu"],
    [role="listbox"] {{
        background: {theme["card_bg"]} !important;
        color: {theme["text"]} !important;
    }}

    [role="option"] {{
        color: {theme["text"]} !important;
        background: {theme["card_bg"]} !important;
    }}

    [role="option"]:hover,
    [aria-selected="true"] {{
        background: rgba(37, 99, 235, 0.14) !important;
        color: {theme["text"]} !important;
    }}

    /* KPI cards: stronger hierarchy and contrast */
    .kpi-card {{
        position: relative;
        overflow: hidden;
    }}

    .kpi-card::before {{
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, {theme["primary"]}, {theme["secondary"]});
    }}

    .kpi-icon {{
        background: rgba(96, 165, 250, 0.16);
        border: 1px solid rgba(96, 165, 250, 0.22);
    }}

    .kpi-label {{
        color: {theme["muted"]} !important;
    }}

    .kpi-value {{
        color: {theme["text"]} !important;
        text-shadow: 0 1px 1px rgba(0,0,0,0.08);
    }}

    .risk-card {{
        box-shadow: 0 8px 24px {theme["shadow"]};
    }}

    /* Native Streamlit metrics */
    [data-testid="stMetric"] {{
        background: {theme["card_bg"]};
        border: 1px solid {theme["card_border"]};
        border-radius: 16px;
        padding: 16px;
        box-shadow: 0 6px 18px {theme["shadow"]};
    }}

    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] p {{
        color: {theme["muted"]} !important;
    }}

    [data-testid="stMetricValue"] {{
        color: {theme["text"]} !important;
    }}

    [data-testid="stMetricDelta"] {{
        font-weight: 700;
    }}

    /* Tabs */
    button[data-baseweb="tab"] {{
        color: {theme["muted"]} !important;
        font-weight: 700;
    }}

    button[data-baseweb="tab"][aria-selected="true"] {{
        color: {theme["primary"]} !important;
    }}

    /* Expanders and containers */
    [data-testid="stExpander"] {{
        background: {theme["card_bg"]};
        border: 1px solid {theme["card_border"]};
        border-radius: 14px;
    }}

    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] summary p {{
        color: {theme["text"]} !important;
    }}

    /* Slider labels and values */
    [data-testid="stSlider"] label,
    [data-testid="stSlider"] [data-testid="stMarkdownContainer"] {{
        color: {theme["text"]} !important;
    }}

    /* Dataframes / tables */
    [data-testid="stDataFrame"] {{
        background: {theme["card_bg"]};
        box-shadow: 0 6px 18px {theme["shadow"]};
    }}

    /* Buttons */
    .stButton > button,
    .stDownloadButton > button {{
        background: {theme["card_bg"]} !important;
        color: {theme["text"]} !important;
        border: 1px solid {theme["card_border"]} !important;
        font-weight: 700;
        transition: all 0.2s ease;
    }}

    .stButton > button:hover,
    .stDownloadButton > button:hover {{
        border-color: {theme["primary"]} !important;
        color: {theme["primary"]} !important;
        transform: translateY(-1px);
    }}

    /* Plotly chart frame */
    [data-testid="stPlotlyChart"] {{
        border: 1px solid {theme["card_border"]};
        border-radius: 16px;
        padding: 4px;
        background: {theme["chart_bg"]};
        box-shadow: 0 6px 18px {theme["shadow"]};
    }}

    /* Section titles */
    .section-title {{
        text-shadow: 0 1px 1px rgba(0,0,0,0.08);
    }}

    /* ========================================================
       MOBILE
       ======================================================== */

    @media (max-width: 900px) {{
        .hero-title {{
            font-size: 28px;
        }}

        .main .block-container {{
            padding-left: 1rem;
            padding-right: 1rem;
        }}

        .kpi-value {{
            font-size: 25px;
        }}
    }}

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# PLOTLY THEME
# ============================================================

def style_figure(fig):
    """
    Apply current dashboard theme to any Plotly figure.
    This allows existing visualizations.py to remain unchanged.
    """

    if fig is None:
        return fig

    fig.update_layout(
        paper_bgcolor=theme["chart_bg"],
        plot_bgcolor=theme["chart_bg"],
        font=dict(
            color=theme["text"],
            family="Inter, Arial, sans-serif",
        ),
        title_font=dict(
            color=theme["text"],
            size=17,
        ),
        legend=dict(
            font=dict(color=theme["text"]),
        ),
        margin=dict(
            l=45,
            r=25,
            t=65,
            b=45,
        ),
        hoverlabel=dict(
            bgcolor=theme["card_bg"],
            bordercolor=theme["card_border"],
            font=dict(color=theme["text"]),
        ),
    )

    fig.update_xaxes(
        color=theme["muted"],
        gridcolor=theme["grid"],
        linecolor=theme["card_border"],
        zerolinecolor=theme["grid"],
        title_font=dict(color=theme["muted"]),
    )

    fig.update_yaxes(
        color=theme["muted"],
        gridcolor=theme["grid"],
        linecolor=theme["card_border"],
        zerolinecolor=theme["grid"],
        title_font=dict(color=theme["muted"]),
    )

    # Improve text visibility inside charts
    for trace in fig.data:

        if hasattr(trace, "textfont"):
            trace.textfont = dict(
                color=theme["text"],
                size=12,
            )

        if hasattr(trace, "insidetextfont"):
            trace.insidetextfont = dict(
                color=theme["text"],
            )

    return fig


def show_chart(fig):
    """Render a Plotly chart using the active theme."""
    st.plotly_chart(
        style_figure(fig),
        width="stretch",
        config={
            "displaylogo": False,
            "responsive": True,
        },
    )


# ============================================================
# DATA
# ============================================================

@st.cache_resource
def load_data():
    """Load and process HR data."""

    try:
        processor = HRDataProcessor(
            "WA_Fn-UseC_-HR-Employee-Attrition.csv"
        )
        return processor

    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return None


# ============================================================
# KPI CARD
# ============================================================

def create_kpi_metric(
    title,
    value,
    change=None,
    change_type="positive",
    icon="📊",
    risk=False,
):
    """Premium theme-aware KPI card."""

    if risk:
        card_class = "risk-card"

        return f"""
        <div class="{card_class}">
            <div class="risk-label">
                {icon} &nbsp; {title}
            </div>

            <div class="risk-value">
                {value}
            </div>

            <div class="kpi-change change-negative">
                {change if change else "High exposure"}
            </div>
        </div>
        """

    change_class = {
        "positive": "change-positive",
        "negative": "change-negative",
        "neutral": "change-neutral",
    }.get(change_type, "change-neutral")

    return f"""
    <div class="kpi-card">

        <div class="kpi-top">
            <div class="kpi-icon">{icon}</div>
        </div>

        <div class="kpi-label">
            {title}
        </div>

        <div class="kpi-value">
            {value}
        </div>

        {
            f'<div class="kpi-change {change_class}">{change}</div>'
            if change
            else ""
        }

    </div>
    """


# ============================================================
# SIDEBAR FILTERS
# ============================================================

def sidebar_filters(processor):

    with st.sidebar:

        st.markdown(
            """
            <div class="sidebar-brand">
                <div class="sidebar-brand-title">
                    👥 HR Command Center
                </div>
                <div class="sidebar-brand-subtitle">
                    Workforce intelligence & retention analytics
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### 🔍 Workforce Filters")

        filters = {}

        departments = [
            "All"
        ] + sorted(
            processor.df["department"]
            .astype(str)
            .unique()
            .tolist()
        )

        filters["department"] = st.selectbox(
            "Department",
            departments,
        )

        genders = [
            "All"
        ] + sorted(
            processor.df["gender"]
            .astype(str)
            .unique()
            .tolist()
        )

        filters["gender"] = st.selectbox(
            "Gender",
            genders,
        )

        job_roles = [
            "All"
        ] + sorted(
            processor.df["jobrole"]
            .astype(str)
            .unique()
            .tolist()
        )

        filters["job_role"] = st.selectbox(
            "Job Role",
            job_roles,
        )

        business_units = [
            "All"
        ] + sorted(
            processor.df["business_unit"]
            .astype(str)
            .unique()
            .tolist()
        )

        filters["business_unit"] = st.selectbox(
            "Business Unit",
            business_units,
        )

        educations = [
            "All"
        ] + sorted(
            processor.df["educationfield"]
            .astype(str)
            .unique()
            .tolist()
        )

        filters["education"] = st.selectbox(
            "Education Field",
            educations,
        )

        min_age = int(processor.df["age"].min())
        max_age = int(processor.df["age"].max())

        filters["age_range"] = st.slider(
            "Age Range",
            min_age,
            max_age,
            (min_age, max_age),
        )

        min_exp = int(processor.df["yearsatcompany"].min())
        max_exp = int(processor.df["yearsatcompany"].max())

        filters["experience_range"] = st.slider(
            "Experience Range (Years)",
            min_exp,
            max_exp,
            (min_exp, max_exp),
        )

        min_salary = int(processor.df["monthlyincome"].min())
        max_salary = int(processor.df["monthlyincome"].max())

        filters["salary_range"] = st.slider(
            "Monthly Income Range ($)",
            min_salary,
            max_salary,
            (min_salary, max_salary),
        )

        return filters


# ============================================================
# KPI DASHBOARD
# ============================================================

def render_kpi_dashboard(processor, df_filtered, kpis):

    st.markdown(
        """
        <div class="section-title">
            📊 Enterprise KPI Overview
        </div>

        <div class="section-subtitle">
            Executive workforce health, retention and compensation indicators
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            create_kpi_metric(
                "Total Employees",
                f"{kpis['total_employees']:,}",
                f"{kpis['active_employees']:,} active",
                "positive",
                "👥",
            ),
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            create_kpi_metric(
                "Active Employees",
                f"{kpis['active_employees']:,}",
                f"{kpis['retention_rate']:.1f}% retention",
                "positive",
                "🟢",
            ),
            unsafe_allow_html=True,
        )

    with col3:
        is_high = kpis["attrition_rate"] > 15

        st.markdown(
            create_kpi_metric(
                "Attrition Rate",
                f"{kpis['attrition_rate']:.1f}%",
                f"{kpis['attrited_employees']} employees left",
                "negative" if is_high else "positive",
                "📉",
            ),
            unsafe_allow_html=True,
        )

    with col4:
        st.markdown(
            create_kpi_metric(
                "Average Salary",
                f"${kpis['avg_salary']:,.0f}",
                f"Median ${kpis['median_salary']:,.0f}",
                "positive",
                "💰",
            ),
            unsafe_allow_html=True,
        )

    col5, col6, col7, col8 = st.columns(4)

    with col5:
        st.markdown(
            create_kpi_metric(
                "Average Experience",
                f"{kpis['avg_experience']:.1f} yrs",
                f"Hiring rate {kpis['hiring_rate']:.1f}%",
                "positive",
                "⏳",
            ),
            unsafe_allow_html=True,
        )

    with col6:
        st.markdown(
            create_kpi_metric(
                "Gender Ratio",
                f"{kpis['gender_ratio']:.2f}:1",
                f"{kpis['male_count']} male | {kpis['female_count']} female",
                "neutral",
                "⚖️",
            ),
            unsafe_allow_html=True,
        )

    with col7:

        overtime_count = (
            int(df_filtered["overtimeflag"].sum())
            if "overtimeflag" in df_filtered.columns
            else 0
        )

        overtime_pct = (
            overtime_count / len(df_filtered) * 100
            if len(df_filtered)
            else 0
        )

        overtime_type = (
            "negative"
            if overtime_pct > 25
            else "positive"
        )

        st.markdown(
            create_kpi_metric(
                "Overtime Workers",
                f"{overtime_pct:.1f}%",
                f"{overtime_count} employees",
                overtime_type,
                "⚡",
            ),
            unsafe_allow_html=True,
        )

    with col8:

        high_performers = (
            int(
                (
                    df_filtered["performancerating"] >= 4
                ).sum()
            )
            if "performancerating" in df_filtered.columns
            else 0
        )

        high_perf_pct = (
            high_performers / len(df_filtered) * 100
            if len(df_filtered)
            else 0
        )

        st.markdown(
            create_kpi_metric(
                "High Performers",
                f"{high_perf_pct:.1f}%",
                f"{high_performers} employees",
                "positive",
                "⭐",
            ),
            unsafe_allow_html=True,
        )


# ============================================================
# ATTRITION ANALYSIS
# ============================================================

def render_attrition_analysis(processor, df_filtered):

    st.markdown(
        """
        <div class="section-title">
            📉 Attrition Analysis
        </div>

        <div class="section-subtitle">
            Identify where employee turnover is concentrated
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)

    with col1:
        show_chart(
            HRVisualizations.attrition_trend(df_filtered)
        )

    with col2:
        show_chart(
            HRVisualizations.attrition_by_department(
                df_filtered
            )
        )

    col3, col4 = st.columns(2)

    with col3:
        show_chart(
            HRVisualizations.attrition_by_age_group(
                df_filtered
            )
        )

    with col4:
        show_chart(
            HRVisualizations.department_heatmap(
                df_filtered
            )
        )


# ============================================================
# WORKFORCE ANALYSIS
# ============================================================

def render_workforce_analysis(processor, df_filtered):

    st.markdown(
        """
        <div class="section-title">
            👥 Workforce Analysis
        </div>

        <div class="section-subtitle">
            Workforce composition, experience and role distribution
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)

    with col1:
        show_chart(
            HRVisualizations.workforce_pyramid(
                df_filtered
            )
        )

    with col2:
        show_chart(
            HRVisualizations.experience_distribution(
                df_filtered
            )
        )

    st.markdown("### Job Role Distribution")

    show_chart(
        HRVisualizations.job_role_distribution(
            df_filtered
        )
    )


# ============================================================
# COMPENSATION
# ============================================================

def render_compensation_analysis(
    processor,
    df_filtered,
):

    st.markdown(
        """
        <div class="section-title">
            💰 Compensation Analysis
        </div>

        <div class="section-subtitle">
            Salary distribution, role compensation and attrition exposure
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)

    with col1:
        show_chart(
            HRVisualizations.salary_distribution(
                df_filtered
            )
        )

    with col2:
        show_chart(
            HRVisualizations.salary_vs_attrition(
                df_filtered
            )
        )

    salary_analysis = processor.get_salary_analysis(
        df_filtered
    )

    st.markdown("### Salary Analysis by Department")

    st.dataframe(
        salary_analysis["by_department"].round(2),
        width="stretch",
    )


# ============================================================
# PERFORMANCE
# ============================================================

def render_performance_analysis(
    processor,
    df_filtered,
):

    st.markdown(
        """
        <div class="section-title">
            ⭐ Performance & Work-Life Balance
        </div>

        <div class="section-subtitle">
            Understand performance patterns and overtime risk
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)

    with col1:
        show_chart(
            HRVisualizations.performance_distribution(
                df_filtered
            )
        )

    with col2:
        show_chart(
            HRVisualizations.overtime_analysis(
                df_filtered
            )
        )


# ============================================================
# RECOMMENDATIONS
# ============================================================

def render_recommendations(
    processor,
    df_filtered,
    kpis,
):

    st.markdown(
        """
        <div class="section-title">
            🎯 Strategic Recommendations
        </div>

        <div class="section-subtitle">
            Automated workforce actions based on current HR indicators
        </div>
        """,
        unsafe_allow_html=True,
    )

    recommendations = processor.generate_recommendations(
        df_filtered,
        kpis,
    )

    if recommendations:

        for rec in recommendations:

            priority = rec["priority"]

            priority_class = {
                "HIGH": "recommendation-high",
                "MEDIUM": "recommendation-medium",
                "LOW": "recommendation-low",
            }.get(
                priority,
                "recommendation-low",
            )

            priority_color = {
                "HIGH": theme["danger"],
                "MEDIUM": theme["warning"],
                "LOW": theme["success"],
            }.get(
                priority,
                theme["primary"],
            )

            rec_html = f"""
            <div class="recommendation-card {priority_class}">

                <strong style="
                    color:{priority_color};
                    font-size:13px;
                ">
                    [{priority}] {rec['category']}
                </strong>

                <p style="
                    color:{theme['text']};
                    margin:8px 0;
                    font-size:14px;
                    line-height:1.6;
                ">
                    {rec['recommendation']}
                </p>

                <small style="
                    color:{theme['muted']};
                ">
                    Impact: {rec['impact']}
                </small>

            </div>
            """

            st.markdown(
                rec_html,
                unsafe_allow_html=True,
            )

    else:
        st.info(
            "No critical recommendations at this time."
        )


# ============================================================
# DETAILED METRICS
# ============================================================

def render_detailed_metrics(
    processor,
    df_filtered,
):

    st.markdown(
        """
        <div class="section-title">
            📋 Detailed Metrics
        </div>
        """,
        unsafe_allow_html=True,
    )

    tab1, tab2, tab3 = st.tabs(
        [
            "Attrition Analysis",
            "Salary Analysis",
            "Retention Factors",
        ]
    )

    with tab1:

        attrition_analysis = (
            processor.get_attrition_analysis(
                df_filtered
            )
        )

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(
                "### Attrition by Department"
            )

            st.bar_chart(
                attrition_analysis[
                    "by_department"
                ]
            )

        with col2:

            st.markdown(
                "### Attrition by Gender"
            )

            st.bar_chart(
                attrition_analysis[
                    "by_gender"
                ]
            )

        col3, col4 = st.columns(2)

        with col3:

            st.markdown(
                "### Attrition by Tenure"
            )

            st.bar_chart(
                attrition_analysis[
                    "by_tenure"
                ]
            )

        with col4:

            st.markdown(
                "### Attrition by Salary Band"
            )

            st.bar_chart(
                attrition_analysis[
                    "by_salary_band"
                ]
            )

    with tab2:

        salary_analysis = (
            processor.get_salary_analysis(
                df_filtered
            )
        )

        st.markdown(
            "### Salary by Job Role (Top 15)"
        )

        st.dataframe(
            salary_analysis[
                "by_job_role"
            ].round(2),
            width="stretch",
        )

    with tab3:

        retention_factors = (
            processor.get_retention_factors(
                df_filtered
            )
        )

        st.markdown(
            "### Factors Affecting Retention"
        )

        factors_df = pd.DataFrame(
            list(
                retention_factors.items()
            ),
            columns=[
                "Factor",
                "Correlation Strength",
            ],
        ).sort_values(
            "Correlation Strength",
            ascending=False,
        ).head(15)

        st.bar_chart(
            factors_df.set_index(
                "Factor"
            )
        )


# ============================================================
# MAIN
# ============================================================

def main():

    # --------------------------------------------------------
    # HERO
    # --------------------------------------------------------

    st.markdown(
        f"""
        <div class="hero">

            <div style="
                display:flex;
                justify-content:space-between;
                align-items:flex-start;
                gap:20px;
                flex-wrap:wrap;
            ">

                <div>

                    <div class="hero-kicker">
                        EXECUTIVE WORKFORCE INTELLIGENCE
                    </div>

                    <div class="hero-title">
                        👥 HR Analytics Dashboard
                    </div>

                    <div class="hero-description">
                        Enterprise workforce intelligence platform
                        powered by the IBM HR Analytics Employee
                        Attrition dataset. Monitor retention,
                        compensation, performance and workforce risk
                        from one interactive dashboard.
                    </div>

                </div>

                <div class="live-badge">
                    ● LIVE ANALYTICS
                </div>

            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------
    # LOAD DATA
    # --------------------------------------------------------

    processor = load_data()

    if processor is None:

        st.error(
            "Failed to load data. Please ensure the CSV file "
            "is in the correct location."
        )

        return

    # --------------------------------------------------------
    # FILTERS
    # --------------------------------------------------------

    filters = sidebar_filters(
        processor
    )

    df_filtered = processor.get_filtered_data(
        filters
    )

    # --------------------------------------------------------
    # KPIs
    # --------------------------------------------------------

    kpis = processor.get_kpis(
        df_filtered
    )

    # --------------------------------------------------------
    # NAVIGATION
    # --------------------------------------------------------

    with st.sidebar:

        st.markdown("---")

        st.markdown(
            "### 📍 Navigation"
        )

        page = st.selectbox(
            "Select Page",
            [
                "Dashboard Overview",
                "Attrition Analysis",
                "Workforce Analysis",
                "Compensation Analysis",
                "Performance Analytics",
                "Detailed Metrics",
                "Data Insights",
            ],
            label_visibility="collapsed",
        )

    # --------------------------------------------------------
    # PAGE ROUTING
    # --------------------------------------------------------

    if page == "Dashboard Overview":

        render_kpi_dashboard(
            processor,
            df_filtered,
            kpis,
        )

        render_attrition_analysis(
            processor,
            df_filtered,
        )

        render_recommendations(
            processor,
            df_filtered,
            kpis,
        )

    elif page == "Attrition Analysis":

        render_attrition_analysis(
            processor,
            df_filtered,
        )

        st.markdown(
            "## 🔍 Attrition Deep Dive"
        )

        attrition_col = [
            col
            for col in processor.df.columns
            if "attrition" in col.lower()
        ][0]

        col1, col2, col3 = st.columns(3)

        with col1:

            total_attrited = (
                df_filtered[attrition_col]
                == "Yes"
            ).sum()

            st.metric(
                "Total Attrited",
                total_attrited,
            )

        with col2:

            attrition_rate = (
                total_attrited
                / len(df_filtered)
                * 100
                if len(df_filtered) > 0
                else 0
            )

            st.metric(
                "Attrition Rate",
                f"{attrition_rate:.1f}%",
            )

        with col3:

            retention_rate = (
                100 - attrition_rate
            )

            st.metric(
                "Retention Rate",
                f"{retention_rate:.1f}%",
            )

        render_recommendations(
            processor,
            df_filtered,
            kpis,
        )

    elif page == "Workforce Analysis":

        render_workforce_analysis(
            processor,
            df_filtered,
        )

    elif page == "Compensation Analysis":

        render_compensation_analysis(
            processor,
            df_filtered,
        )

    elif page == "Performance Analytics":

        render_performance_analysis(
            processor,
            df_filtered,
        )

    elif page == "Detailed Metrics":

        render_detailed_metrics(
            processor,
            df_filtered,
        )

    elif page == "Data Insights":

        st.markdown(
            """
            <div class="section-title">
                📊 Data Summary
            </div>
            """,
            unsafe_allow_html=True,
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Records in View",
                len(df_filtered),
            )

        with col2:
            st.metric(
                "Total Records",
                len(processor.df),
            )

        with col3:
            st.metric(
                "Columns",
                len(processor.df.columns),
            )

        st.markdown(
            "### Dataset Overview"
        )

        st.dataframe(
            df_filtered.head(20),
            width="stretch",
        )

        st.markdown(
            "### Statistical Summary"
        )

        st.dataframe(
            df_filtered.describe(),
            width="stretch",
        )

        st.markdown(
            "### Data Quality"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Missing Values",
                processor.df.isnull()
                .sum()
                .sum(),
            )

        with col2:

            st.metric(
                "Duplicate Rows",
                processor.df.duplicated()
                .sum(),
            )


# ============================================================
# RUN
# ============================================================

if __name__ == "__main__":
    main()
