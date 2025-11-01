# Singapore Career Pulse: EDA Project Plan
## Exploratory Data Analysis & Storytelling with Python

**Project Goal:** Create an interactive Streamlit dashboard that tells a compelling story about Singapore's job market through data-driven insights, demonstrating modern EDA techniques and best practices.

**Target Audience:** Students learning EDA techniques and data storytelling
**Tools:** Python, Pandas, Seaborn, Matplotlib, Plotly, Streamlit
**Dataset:** 1M+ Singapore job postings from a public job portal (2023)

---

## 📖 The Story Narrative: "The Singapore Job Market Landscape"

### Core Story Arc

**Act 1: The Market Overview**
*"What does Singapore's job market look like?"*
- Set the scene with high-level statistics
- Industry distribution and market composition
- Employment type patterns

**Act 2: The Compensation Reality**
*"What are jobs really paying?"*
- Salary distributions across industries
- Experience vs. compensation analysis
- Identify high-paying sectors and roles

**Act 3: The Skills Premium**
*"What skills command the highest value?"*
- Technology and specialized skills analysis
- Job title analysis and keyword extraction
- Industry-specific skill demands

**Act 4: The Hiring Dynamics**
*"How competitive is the market?"*
- Application rates and view patterns
- Time-to-close analysis
- Reposting patterns (hard-to-fill roles)

**Act 5: The Actionable Insights**
*"What can job seekers and employers learn?"*
- Key recommendations for job seekers
- Insights for employers
- Future market predictions

---

## 🎯 Key Research Questions

### For Job Seekers
1. Which industries offer the highest salaries?
2. How does experience level impact compensation?
3. Which skills are most in-demand?
4. What's the competition like (views vs. applications)?
5. Which roles have the most vacancies?

### For Employers
1. Which positions take longest to fill?
2. What salary ranges attract the most applications?
3. Which industries have the highest reposting rates?
4. How do recruitment agencies perform vs. direct hiring?

### For Education
1. What entry-level opportunities exist?
2. Which fields have the most fresh graduate roles?
3. What's the salary progression by experience level?

---

## 📊 Visualization Plan

### 1. Dashboard Structure (Streamlit Multi-Page App)

```
📱 Singapore Career Pulse Dashboard
│
├── 🏠 Home / Executive Summary
│   ├── Key metrics cards (total jobs, avg salary, top industry)
│   ├── Dataset overview
│   └── Quick insights highlights
│
├── 🏭 Industry Landscape
│   ├── Industry distribution (treemap)
│   ├── Jobs by employment type (stacked bar)
│   ├── Industry growth indicators
│   └── Industry comparison table
│
├── 💰 Salary Intelligence
│   ├── Overall salary distribution (histogram + KDE)
│   ├── Salary by industry (box plot)
│   ├── Salary by experience level (violin plot)
│   ├── Salary heatmap (industry × experience)
│   └── Top 10 highest paying roles (bar chart)
│
├── 🎓 Experience & Skills Analysis
│   ├── Experience requirements distribution
│   ├── Position level breakdown (pie/donut)
│   ├── Skills word cloud
│   ├── Top job titles analysis
│   └── Skills premium analysis
│
├── 📈 Market Dynamics
│   ├── Applications vs. Views scatter plot
│   ├── Competition index by industry
│   ├── Repost analysis (hard-to-fill roles)
│   ├── Vacancy trends
│   └── Time series: posting activity
│
└── 🎯 Insights & Recommendations
    ├── Key findings summary
    ├── Job seeker recommendations
    ├── Employer insights
    └── Interactive job search tool
```

### 2. Specific Visualizations & EDA Techniques

#### A. Univariate Analysis
| Visualization | Purpose | EDA Technique | Library |
|--------------|---------|---------------|---------|
| Salary Distribution | Understand compensation spread | Histogram, KDE, statistics | Seaborn `distplot`/`histplot` |
| Industry Frequency | Market composition | Bar chart, percentage | Matplotlib/Seaborn |
| Experience Distribution | Entry barrier analysis | Count plot | Seaborn `countplot` |
| Position Level Pie | Role seniority breakdown | Proportions | Matplotlib/Plotly |

#### B. Bivariate Analysis
| Visualization | Purpose | EDA Technique | Library |
|--------------|---------|---------------|---------|
| Salary vs. Experience | Career progression insights | Scatter plot, regression | Seaborn `regplot` |
| Industry vs. Salary | Sector comparison | Box plot, violin plot | Seaborn `boxplot`/`violinplot` |
| Views vs. Applications | Competition analysis | Scatter plot, correlation | Seaborn `scatterplot` |
| Employment Type vs. Salary | Contract value analysis | Strip plot | Seaborn `stripplot` |

#### C. Multivariate Analysis
| Visualization | Purpose | EDA Technique | Library |
|--------------|---------|---------------|---------|
| Salary Heatmap | Industry × Experience analysis | Pivot table + heatmap | Seaborn `heatmap` |
| Pair Plot | Multi-variable relationships | Pairwise scatter | Seaborn `pairplot` |
| Correlation Matrix | Feature relationships | Correlation heatmap | Seaborn `heatmap` |
| 3D Scatter | Salary-Experience-Applications | 3D visualization | Plotly |

#### D. Advanced Visualizations
| Visualization | Purpose | EDA Technique | Library |
|--------------|---------|---------------|---------|
| Industry Treemap | Hierarchical market view | Hierarchical visualization | Plotly |
| Skills Word Cloud | Popular keywords | Text analysis | WordCloud |
| Geospatial Map | Location analysis (if available) | Mapping | Plotly/Folium |
| Animated Timeline | Posting trends over time | Time series | Plotly Express |
| Sunburst Chart | Category hierarchy | Nested proportions | Plotly |

---

## 🛠️ Technical Implementation Plan

### Phase 1: Data Preparation (Week 1, Day 1)
```python
# Tasks:
□ Load and inspect dataset
□ Handle missing values
□ Parse JSON fields (categories)
□ Data type conversions
□ Feature engineering:
  - Salary midpoint calculation
  - Salary range calculation
  - Application rate (apps/views)
  - Time to expiry
  - Experience bins (Entry/Mid/Senior)
□ Outlier detection and handling
□ Create cleaned dataset
```

**EDA Techniques Demonstrated:**
- `df.info()`, `df.describe()`, `df.isnull().sum()`
- JSON parsing with `json.loads()`
- Feature engineering with `apply()` and `lambda`
- Outlier detection with IQR method

### Phase 2: Exploratory Analysis (Week 1, Day 2)
```python
# Tasks:
□ Univariate analysis (distributions)
□ Bivariate analysis (relationships)
□ Correlation analysis
□ Statistical summaries by groups
□ Hypothesis generation
□ Document key findings
```

**EDA Techniques Demonstrated:**
- Summary statistics with `groupby()` and `agg()`
- Distribution plots
- Correlation matrices
- Cross-tabulations with `pd.crosstab()`

### Phase 3: Visualization Development (Week 1, Day 3-4)
```python
# Tasks:
□ Create base visualizations (Matplotlib/Seaborn)
□ Enhance with Plotly for interactivity
□ Develop custom styling/themes
□ Create reusable plotting functions
□ Generate insights for each viz
```

**EDA Techniques Demonstrated:**
- Matplotlib customization
- Seaborn styling
- Plotly interactivity
- Subplot creation

### Phase 4: Streamlit Dashboard (Week 1, Day 5)
```python
# Tasks:
□ Setup multi-page Streamlit app
□ Implement navigation
□ Add interactive filters (industry, salary, experience)
□ Integrate visualizations
□ Add narrative text and insights
□ Create downloadable reports
□ Polish UI/UX
```

**Streamlit Features:**
- `st.sidebar` for filters
- `st.tabs()` for organization
- `st.metric()` for KPIs
- `st.plotly_chart()` for interactive plots
- `st.cache_data()` for performance

### Phase 5: Documentation & Presentation (Week 1, Day 6)
```python
# Tasks:
□ Code documentation
□ README with setup instructions
□ Insights document
□ Presentation slides
□ Demo video (optional)
```

---

## 📁 Project Structure

```
singapore_career_pulse/
│
├── data/
│   ├── SGJobData.csv                 # Raw data
│   ├── cleaned_job_data.csv          # Processed data
│   └── DATA_CATALOG.md               # Data documentation
│
├── notebooks/
│   ├── 01_data_exploration.ipynb     # Initial EDA
│   ├── 02_data_cleaning.ipynb        # Cleaning process
│   ├── 03_feature_engineering.ipynb  # Feature creation
│   └── 04_visualization_dev.ipynb    # Viz prototypes
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py                # Data loading utilities
│   ├── data_processor.py             # Cleaning & processing
│   ├── feature_engineer.py           # Feature engineering
│   ├── visualizations.py             # Plotting functions
│   └── utils.py                      # Helper functions
│
├── streamlit_app/
│   ├── app.py                        # Main Streamlit app
│   ├── pages/
│   │   ├── 1_🏭_Industry_Landscape.py
│   │   ├── 2_💰_Salary_Intelligence.py
│   │   ├── 3_🎓_Experience_Skills.py
│   │   ├── 4_📈_Market_Dynamics.py
│   │   └── 5_🎯_Insights.py
│   ├── config.py                     # App configuration
│   └── style.css                     # Custom styling
│
├── outputs/
│   ├── figures/                      # Static images
│   └── reports/                      # Generated reports
│
├── requirements.txt                   # Python dependencies
├── README.md                          # Project documentation
├── PROJECT_PLAN.md                    # This file
└── .gitignore
```

---

## 🎨 Design Principles

### Visual Design
1. **Consistency:** Use a unified color palette (e.g., Singapore flag colors: red, white)
2. **Clarity:** Each visualization should answer ONE question clearly
3. **Interactivity:** Allow users to explore data (filters, hover, zoom)
4. **Context:** Always provide titles, labels, and insights text
5. **Responsiveness:** Mobile-friendly layouts

### Storytelling
1. **Hook:** Start with a surprising insight
2. **Flow:** Guide users from general to specific
3. **Evidence:** Support claims with data
4. **Action:** End with actionable recommendations
5. **Engagement:** Ask questions, encourage exploration

### Code Quality
1. **Modularity:** Reusable functions
2. **Documentation:** Clear docstrings
3. **Performance:** Cache expensive operations
4. **Error Handling:** Graceful failures
5. **Best Practices:** PEP 8 compliance

---

## 🎓 Educational Outcomes

### EDA Techniques Students Will Learn

#### Data Understanding
- Loading large datasets efficiently
- Data profiling and quality assessment
- Handling missing data strategies
- Data type conversions and parsing

#### Data Cleaning
- Outlier detection (IQR, Z-score methods)
- Handling duplicates
- String manipulation and standardization
- JSON parsing and nested data handling

#### Feature Engineering
- Creating derived metrics
- Binning continuous variables
- Extracting information from text
- Aggregation and grouping

#### Visualization Techniques
- Choosing appropriate chart types
- Color theory and design principles
- Interactive vs. static visualizations
- Dashboard composition

#### Statistical Analysis
- Descriptive statistics
- Correlation analysis
- Distribution analysis
- Group comparisons

#### Storytelling
- Finding narrative in data
- Structuring insights
- Presenting to different audiences
- Creating actionable recommendations

---

## 📊 Key Metrics to Calculate

### Market Overview
- Total job postings
- Unique companies
- Average jobs per company
- Jobs by employment type (%)

### Compensation Metrics
- Mean, median salary by industry
- Salary percentiles (25th, 50th, 75th, 90th)
- Salary range spread
- Compensation per year of experience

### Competition Metrics
- Application rate (applications/views)
- Average applications per posting
- Average views per posting
- Competition index by industry

### Time Metrics
- Average time to close
- Posting to expiry duration
- Repost frequency

### Demand Indicators
- Top 20 most common job titles
- Top 10 skills mentioned
- Position level distribution
- Vacancy counts by role

---

## 🚀 Stretch Goals (If Time Permits)

1. **Machine Learning Integration**
   - Salary prediction model
   - Job category classification
   - Clustering similar jobs

2. **Natural Language Processing**
   - Job title sentiment analysis
   - Skill extraction from titles
   - Company name analysis

3. **Advanced Interactivity**
   - Job recommendation system
   - Salary negotiation calculator
   - Career path simulator

4. **External Data Integration**
   - Compare with industry benchmarks
   - Integrate with LinkedIn data
   - Economic indicators correlation

5. **Deployment**
   - Deploy on Streamlit Cloud
   - Create shareable link
   - Add authentication

---

## ⚠️ Potential Challenges & Solutions

| Challenge | Solution |
|-----------|----------|
| Large dataset (266 MB) | Use chunking, sampling for prototyping, optimize with caching |
| JSON parsing complexity | Create utility functions, handle edge cases |
| Missing salary data | Analyze missingness patterns, impute carefully or exclude |
| Outliers in salary | Use robust statistics (median), winsorization, or cap values |
| Category multi-classification | Parse JSON arrays, create binary columns or focus on primary category |
| Performance in Streamlit | Use `@st.cache_data`, load data once, optimize queries |
| Text analysis complexity | Start simple (word count), progress to word clouds, then NLP |

---

## 📅 Suggested Timeline (1 Week Sprint)

### Day 1: Foundation (4 hours)
- ✅ Data loading and initial exploration
- ✅ Data cleaning and preprocessing
- ✅ Basic statistical summaries

### Day 2: Deep Dive (4 hours)
- ✅ Feature engineering
- ✅ Comprehensive EDA in Jupyter
- ✅ Generate initial insights

### Day 3: Visualization I (4 hours)
- ✅ Create core visualizations (Matplotlib/Seaborn)
- ✅ Salary analysis plots
- ✅ Industry analysis plots

### Day 4: Visualization II (4 hours)
- ✅ Interactive Plotly visualizations
- ✅ Advanced/creative visualizations
- ✅ Refine and polish

### Day 5: Dashboard Development (6 hours)
- ✅ Streamlit app structure
- ✅ Integrate all visualizations
- ✅ Add interactivity and filters
- ✅ Write narrative content

### Day 6: Polish & Present (4 hours)
- ✅ Final testing and bug fixes
- ✅ Documentation
- ✅ Create presentation materials
- ✅ Rehearse demo

**Total Estimated Time:** 26 hours

---

## 🎯 Success Criteria

### Technical Excellence
- [ ] Clean, well-documented code
- [ ] Efficient data processing (<5 sec load time)
- [ ] 15+ high-quality visualizations
- [ ] Interactive Streamlit dashboard
- [ ] Reproducible analysis

### Analytical Depth
- [ ] 10+ actionable insights
- [ ] Statistical rigor
- [ ] Multiple analytical perspectives
- [ ] Evidence-based conclusions

### Presentation Quality
- [ ] Compelling narrative
- [ ] Professional visual design
- [ ] Clear communication
- [ ] Engaging for audience

### Educational Value
- [ ] Demonstrates 10+ EDA techniques
- [ ] Includes code examples
- [ ] Teachable moments highlighted
- [ ] Reusable for future projects

---

## 📚 Required Libraries

```txt
# Core Data Science
pandas>=2.0.0
numpy>=1.24.0

# Visualization
matplotlib>=3.7.0
seaborn>=0.12.0
plotly>=5.14.0

# Dashboard
streamlit>=1.24.0

# Text Analysis
wordcloud>=1.9.0

# Utilities
python-dateutil>=2.8.0
openpyxl>=3.1.0  # For Excel export

# Optional: ML/Advanced
scikit-learn>=1.3.0
nltk>=3.8.0
```

---

## 🎤 Presentation Tips for Class

### Demo Flow
1. **Start with Impact** (2 min)
   - Show the final dashboard
   - Highlight 2-3 surprising insights

2. **The Journey** (10 min)
   - Walk through data challenges
   - Show key EDA techniques
   - Explain visualization choices

3. **Live Interaction** (5 min)
   - Let students explore dashboard
   - Answer "what if" questions
   - Demonstrate filters

4. **Code Deep-Dive** (8 min)
   - Show 2-3 code examples
   - Explain design decisions
   - Share lessons learned

5. **Takeaways** (5 min)
   - Key EDA principles
   - Recommended resources
   - Next steps for students

### Key Messages
- EDA is iterative, not linear
- Visualizations tell stories
- Domain knowledge enhances analysis
- Tools are means, insights are ends
- Always validate assumptions

---

## 💡 Unique Insights to Explore

1. **The "Skills Tax"**: Calculate premium for tech skills
2. **Experience Paradox**: Entry-level jobs requiring 3+ years
3. **Repost Patterns**: Industries with highest churn
4. **View-to-Application Drop-off**: What makes jobs unattractive?
5. **Agency vs. Direct**: Success rates comparison
6. **Salary Transparency**: How it affects applications
7. **Vacancy Clusters**: Multiple openings = company growth?
8. **Time Dynamics**: Best time to post jobs

---

## 🔗 Additional Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Seaborn Gallery](https://seaborn.pydata.org/examples/index.html)
- [Plotly Chart Types](https://plotly.com/python/)
- [Data Storytelling Guide](https://www.storytellingwithdata.com/)
- [Singapore Labour Market Stats](https://stats.mom.gov.sg/)

---

**Next Steps:**
1. Review and approve this plan
2. Set up development environment
3. Begin Phase 1: Data Preparation
4. Schedule check-ins for each phase

---

*"Data is not just numbers, it's stories waiting to be told."*

**Project Lead:** [Your Name]
**Version:** 1.0
**Last Updated:** 2025-10-31
