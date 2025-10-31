"""
Singapore Career Pulse - Main Streamlit Dashboard
Interactive data exploration of Singapore's job market
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import sys

# Page configuration
st.set_page_config(
    page_title="Singapore Career Pulse",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Add src to path
sys.path.append('../src')

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #555;
        text-align: center;
        padding-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .insight-box {
        background-color: #e8f4f8;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border-left: 4px solid #2ecc71;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    """Load the processed data with caching"""
    data_path = Path('../data/cleaned_job_data.csv')

    if not data_path.exists():
        st.error("❌ Processed data not found! Please run `python process_data.py` first.")
        st.stop()

    df = pd.read_csv(data_path)

    # Convert date columns
    date_cols = ['metadata_expiryDate', 'metadata_newPostingDate', 'metadata_originalPostingDate']
    for col in date_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')

    return df


# Load data
with st.spinner('Loading data...'):
    df = load_data()

# Header
st.markdown('<p class="main-header">📊 Singapore Career Pulse</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Exploring Singapore\'s Job Market Through Data</p>', unsafe_allow_html=True)

st.markdown("---")

# Sidebar
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/4/48/Flag_of_Singapore.svg/320px-Flag_of_Singapore.svg.png", width=100)
    st.title("🔍 Filters")

    st.markdown("### Data Selection")

    # Category filter
    categories = ['All'] + sorted(df['primary_category'].dropna().unique().tolist())
    selected_category = st.selectbox("Select Industry", categories)

    # Experience level filter
    exp_levels = ['All'] + sorted(df['experience_level'].dropna().unique().tolist())
    selected_exp = st.selectbox("Experience Level", exp_levels)

    # Position level filter
    positions = ['All'] + sorted(df['position_level_clean'].dropna().unique().tolist())
    selected_position = st.selectbox("Position Level", positions)

    # Salary range filter
    salary_range = st.slider(
        "Monthly Salary Range (SGD)",
        min_value=0,
        max_value=int(df['salary_midpoint'].max()) if df['salary_midpoint'].notna().any() else 20000,
        value=(0, 15000),
        step=500
    )

    # Employment type filter
    emp_types = ['All'] + sorted(df['employmentTypes'].dropna().unique().tolist())
    selected_emp_type = st.selectbox("Employment Type", emp_types)

    st.markdown("---")
    st.markdown("### About")
    st.info("This dashboard analyzes 1M+ job postings from Singapore's MyCareersFuture portal to uncover insights about the job market.")

# Apply filters
filtered_df = df.copy()

if selected_category != 'All':
    filtered_df = filtered_df[filtered_df['primary_category'] == selected_category]

if selected_exp != 'All':
    filtered_df = filtered_df[filtered_df['experience_level'] == selected_exp]

if selected_position != 'All':
    filtered_df = filtered_df[filtered_df['position_level_clean'] == selected_position]

if selected_emp_type != 'All':
    filtered_df = filtered_df[filtered_df['employmentTypes'] == selected_emp_type]

# Apply salary filter (only to rows with salary data)
filtered_df = filtered_df[
    (filtered_df['salary_midpoint'].isna()) |
    ((filtered_df['salary_midpoint'] >= salary_range[0]) &
     (filtered_df['salary_midpoint'] <= salary_range[1]))
]

# Key Metrics
st.markdown("## 📈 Key Metrics")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "Total Jobs",
        f"{len(filtered_df):,}",
        delta=f"{len(filtered_df) - len(df):,}" if len(filtered_df) != len(df) else None
    )

with col2:
    unique_companies = filtered_df['postedCompany_name'].nunique()
    st.metric("Companies", f"{unique_companies:,}")

with col3:
    median_salary = filtered_df['salary_midpoint'].median()
    if pd.notna(median_salary):
        st.metric("Median Salary", f"${median_salary:,.0f}")
    else:
        st.metric("Median Salary", "N/A")

with col4:
    avg_exp = filtered_df['minimumYearsExperience'].mean()
    st.metric("Avg Experience", f"{avg_exp:.1f} yrs")

with col5:
    total_views = filtered_df['metadata_totalNumberOfView'].sum()
    st.metric("Total Views", f"{total_views:,}")

st.markdown("---")

# Main content tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🏭 Industry Overview",
    "💰 Salary Analysis",
    "📊 Market Dynamics",
    "🎓 Skills & Experience",
    "🎯 Key Insights"
])

# TAB 1: Industry Overview
with tab1:
    st.markdown("### Industry Distribution")

    col1, col2 = st.columns([2, 1])

    with col1:
        # Top categories
        top_n = 15
        category_counts = filtered_df['primary_category'].value_counts().head(top_n)

        fig = px.bar(
            x=category_counts.values,
            y=category_counts.index,
            orientation='h',
            title=f'Top {top_n} Industries by Job Postings',
            labels={'x': 'Number of Jobs', 'y': 'Industry'},
            color=category_counts.values,
            color_continuous_scale='Blues'
        )
        fig.update_layout(showlegend=False, height=500)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Employment type distribution
        emp_dist = filtered_df['employmentTypes'].value_counts()

        fig = px.pie(
            values=emp_dist.values,
            names=emp_dist.index,
            title='Employment Types',
            hole=0.4
        )
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)

        # Position level distribution
        pos_dist = filtered_df['position_level_clean'].value_counts().head(6)

        fig = px.pie(
            values=pos_dist.values,
            names=pos_dist.index,
            title='Position Levels',
            hole=0.4
        )
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)

    # Category insights
    st.markdown("### 💡 Industry Insights")
    col1, col2, col3 = st.columns(3)

    with col1:
        top_category = filtered_df['primary_category'].mode()[0] if len(filtered_df) > 0 else "N/A"
        top_count = (filtered_df['primary_category'] == top_category).sum()
        st.markdown(f"""
        <div class="insight-box">
        <h4>🏆 Top Industry</h4>
        <p><strong>{top_category}</strong></p>
        <p>{top_count:,} job postings</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        most_competitive = filtered_df.groupby('primary_category')['application_rate'].mean().idxmax()
        st.markdown(f"""
        <div class="insight-box">
        <h4>🔥 Most Competitive</h4>
        <p><strong>{most_competitive}</strong></p>
        <p>Highest application rate</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        most_vacant = filtered_df.groupby('primary_category')['numberOfVacancies'].sum().idxmax()
        st.markdown(f"""
        <div class="insight-box">
        <h4>📢 Most Vacancies</h4>
        <p><strong>{most_vacant}</strong></p>
        <p>Hiring multiple positions</p>
        </div>
        """, unsafe_allow_html=True)

# TAB 2: Salary Analysis
with tab2:
    st.markdown("### Salary Distribution")

    # Filter for non-null salaries
    df_salary = filtered_df[filtered_df['salary_midpoint'].notna()].copy()

    if len(df_salary) == 0:
        st.warning("No salary data available for the selected filters.")
    else:
        col1, col2 = st.columns([2, 1])

        with col1:
            # Histogram
            fig = px.histogram(
                df_salary,
                x='salary_midpoint',
                nbins=50,
                title='Salary Distribution',
                labels={'salary_midpoint': 'Monthly Salary (SGD)'},
                color_discrete_sequence=['#1f77b4']
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            # Salary statistics
            st.markdown("#### 📊 Salary Stats")
            stats = df_salary['salary_midpoint'].describe()

            st.metric("Mean", f"${stats['mean']:,.0f}")
            st.metric("Median", f"${stats['50%']:,.0f}")
            st.metric("75th Percentile", f"${stats['75%']:,.0f}")
            st.metric("90th Percentile", f"${df_salary['salary_midpoint'].quantile(0.9):,.0f}")

        st.markdown("### Salary by Industry")

        # Top industries by median salary
        top_salary_industries = df_salary.groupby('primary_category')['salary_midpoint'].agg(['median', 'count']).sort_values('median', ascending=False).head(15)

        fig = px.bar(
            x=top_salary_industries['median'],
            y=top_salary_industries.index,
            orientation='h',
            title='Top 15 Industries by Median Salary',
            labels={'x': 'Median Monthly Salary (SGD)', 'y': 'Industry'},
            color=top_salary_industries['median'],
            color_continuous_scale='Greens'
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)

        # Salary vs Experience
        st.markdown("### Salary vs Experience")

        fig = px.scatter(
            df_salary[df_salary['minimumYearsExperience'] <= 20],
            x='minimumYearsExperience',
            y='salary_midpoint',
            title='Salary vs Years of Experience',
            labels={'minimumYearsExperience': 'Years of Experience', 'salary_midpoint': 'Monthly Salary (SGD)'},
            opacity=0.3,
            trendline='ols',
            color_discrete_sequence=['#ff7f0e']
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

# TAB 3: Market Dynamics
with tab3:
    st.markdown("### Job Market Competition")

    df_engagement = filtered_df[
        (filtered_df['metadata_totalNumberOfView'] > 0) &
        (filtered_df['application_rate'] < 1)
    ].copy()

    col1, col2, col3 = st.columns(3)

    with col1:
        avg_views = filtered_df['metadata_totalNumberOfView'].mean()
        st.metric("Avg Views per Job", f"{avg_views:.0f}")

    with col2:
        avg_apps = filtered_df['metadata_totalNumberJobApplication'].mean()
        st.metric("Avg Applications per Job", f"{avg_apps:.0f}")

    with col3:
        if len(df_engagement) > 0:
            avg_rate = df_engagement['application_rate'].mean()
            st.metric("Avg Application Rate", f"{avg_rate:.1%}")
        else:
            st.metric("Avg Application Rate", "N/A")

    # Views vs Applications
    if len(df_engagement) > 0:
        sample_size = min(5000, len(df_engagement))
        sample = df_engagement.sample(n=sample_size)

        fig = px.scatter(
            sample,
            x='metadata_totalNumberOfView',
            y='metadata_totalNumberJobApplication',
            title='Job Views vs Applications',
            labels={'metadata_totalNumberOfView': 'Total Views', 'metadata_totalNumberJobApplication': 'Total Applications'},
            opacity=0.5,
            color='primary_category'
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)

    # Repost analysis
    st.markdown("### Hard-to-Fill Roles")

    col1, col2 = st.columns(2)

    with col1:
        repost_dist = filtered_df['metadata_repostCount'].value_counts().sort_index().head(5)

        fig = px.bar(
            x=repost_dist.index,
            y=repost_dist.values,
            title='Repost Count Distribution',
            labels={'x': 'Number of Reposts', 'y': 'Number of Jobs'}
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        hard_to_fill_pct = (filtered_df['is_hard_to_fill'].sum() / len(filtered_df) * 100) if len(filtered_df) > 0 else 0
        st.metric("Hard-to-Fill Roles", f"{hard_to_fill_pct:.1f}%")

        reposted_pct = ((filtered_df['metadata_repostCount'] > 0).sum() / len(filtered_df) * 100) if len(filtered_df) > 0 else 0
        st.metric("Reposted Jobs", f"{reposted_pct:.1f}%")

# TAB 4: Skills & Experience
with tab4:
    st.markdown("### Experience Requirements")

    col1, col2 = st.columns(2)

    with col1:
        exp_dist = filtered_df['experience_level'].value_counts()

        fig = px.pie(
            values=exp_dist.values,
            names=exp_dist.index,
            title='Jobs by Experience Level',
            hole=0.4
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        exp_salary = filtered_df[filtered_df['salary_midpoint'].notna()].groupby('experience_level')['salary_midpoint'].mean().sort_values()

        fig = px.bar(
            x=exp_salary.values,
            y=exp_salary.index,
            orientation='h',
            title='Average Salary by Experience Level',
            labels={'x': 'Average Salary (SGD)', 'y': 'Experience Level'},
            color=exp_salary.values,
            color_continuous_scale='Viridis'
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

    # Job titles
    st.markdown("### 📋 Top Job Titles")

    top_titles = filtered_df['title'].value_counts().head(20)

    fig = px.bar(
        x=top_titles.values,
        y=top_titles.index,
        orientation='h',
        title='Top 20 Job Titles',
        labels={'x': 'Count', 'y': 'Job Title'}
    )
    fig.update_layout(height=600)
    st.plotly_chart(fig, use_container_width=True)

# TAB 5: Key Insights
with tab5:
    st.markdown("## 🎯 Key Insights from the Data")

    st.markdown("""
    ### 🏭 Market Overview
    """)

    insights_col1, insights_col2 = st.columns(2)

    with insights_col1:
        st.markdown(f"""
        <div class="insight-box">
        <h4>📊 Dataset Size</h4>
        <ul>
        <li><strong>{len(df):,}</strong> total job postings analyzed</li>
        <li><strong>{df['postedCompany_name'].nunique():,}</strong> unique companies</li>
        <li><strong>{df['primary_category'].nunique()}</strong> different industries</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

    with insights_col2:
        top_3_cats = df['primary_category'].value_counts().head(3)
        st.markdown(f"""
        <div class="insight-box">
        <h4>🏆 Top Industries</h4>
        <ol>
        <li><strong>{top_3_cats.index[0]}</strong>: {top_3_cats.values[0]:,} jobs</li>
        <li><strong>{top_3_cats.index[1]}</strong>: {top_3_cats.values[1]:,} jobs</li>
        <li><strong>{top_3_cats.index[2]}</strong>: {top_3_cats.values[2]:,} jobs</li>
        </ol>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    ### 💰 Salary Insights
    """)

    df_with_salary = df[df['salary_midpoint'].notna()]

    insights_col1, insights_col2, insights_col3 = st.columns(3)

    with insights_col1:
        median = df_with_salary['salary_midpoint'].median()
        st.markdown(f"""
        <div class="insight-box">
        <h4>💵 Median Salary</h4>
        <h2 style="color: #1f77b4;">${median:,.0f}</h2>
        <p>per month</p>
        </div>
        """, unsafe_allow_html=True)

    with insights_col2:
        top_paying = df_with_salary.groupby('primary_category')['salary_midpoint'].median().idxmax()
        top_salary = df_with_salary.groupby('primary_category')['salary_midpoint'].median().max()
        st.markdown(f"""
        <div class="insight-box">
        <h4>🥇 Highest Paying</h4>
        <p><strong>{top_paying}</strong></p>
        <h3 style="color: #2ecc71;">${top_salary:,.0f}</h3>
        </div>
        """, unsafe_allow_html=True)

    with insights_col3:
        percentile_90 = df_with_salary['salary_midpoint'].quantile(0.9)
        st.markdown(f"""
        <div class="insight-box">
        <h4>📈 90th Percentile</h4>
        <h2 style="color: #e74c3c;">${percentile_90:,.0f}</h2>
        <p>Top 10% earn above</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    ### 📊 Recommendations

    #### For Job Seekers:
    1. **Target High-Demand Industries**: Focus on the top industries with the most job postings
    2. **Skill Development**: Consider upskilling in high-paying sectors
    3. **Experience Matters**: Each year of experience typically adds to salary potential
    4. **Track Application Rates**: Lower application rates may indicate less competition

    #### For Employers:
    1. **Competitive Salaries**: Benchmark against industry medians to attract talent
    2. **Clear Job Descriptions**: Jobs with clear titles and requirements get better engagement
    3. **Repost Strategy**: If a job needs reposting, review requirements and compensation
    4. **Market Timing**: Consider market trends when posting positions

    #### For Policymakers & Educators:
    1. **Skills Gap**: Focus training programs on high-demand, high-paying industries
    2. **Entry-Level Opportunities**: Many jobs require experience - consider internship programs
    3. **Industry Growth**: Support growing sectors with infrastructure and incentives
    """)

    # Download filtered data
    st.markdown("---")
    st.markdown("### 📥 Download Data")

    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Filtered Data as CSV",
        data=csv,
        file_name='singapore_jobs_filtered.csv',
        mime='text/csv'
    )

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem 0;'>
    <p><strong>Singapore Career Pulse</strong> | Data Analytics Dashboard</p>
    <p>Data source: MyCareersFuture (MCF) Portal | For educational purposes</p>
</div>
""", unsafe_allow_html=True)
