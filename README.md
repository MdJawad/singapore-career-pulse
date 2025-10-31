# 📊 Singapore Career Pulse

**An Interactive Data Analytics Dashboard for Singapore's Job Market**

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.24+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 🎯 Project Overview

Singapore Career Pulse is a comprehensive data analytics project that explores 1M+ job postings from Singapore's MyCareersFuture (MCF) portal. The project demonstrates modern EDA (Exploratory Data Analysis) techniques using Python, Pandas, Seaborn, Matplotlib, and Plotly, presented through an interactive Streamlit dashboard.

### Key Features

- **📈 Comprehensive Data Processing Pipeline**: Automated data cleaning, feature engineering, and preprocessing
- **🎨 Interactive Visualizations**: 15+ interactive charts and plots using Plotly
- **🔍 Smart Filtering**: Dynamic filters for industry, experience, salary, and more
- **💡 Actionable Insights**: Data-driven recommendations for job seekers and employers
- **📊 Real-time Analytics**: Instant updates based on user selections
- **📥 Data Export**: Download filtered datasets for further analysis

## 📁 Project Structure

```
singapore_career_pulse/
│
├── data/
│   ├── SGJobData.csv                 # Raw dataset (266 MB, 1M+ records)
│   ├── cleaned_job_data.csv          # Processed dataset
│   └── DATA_CATALOG.md               # Data dictionary
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py                # Data loading utilities
│   ├── data_processor.py             # Cleaning & preprocessing
│   ├── feature_engineer.py           # Feature engineering
│   ├── visualizations.py             # Plotting functions
│   └── utils.py                      # Helper functions
│
├── notebooks/
│   └── 01_data_processing_and_eda.ipynb   # Comprehensive EDA notebook
│
├── streamlit_app/
│   ├── app.py                        # Main dashboard
│   └── pages/                        # Multi-page components
│
├── outputs/
│   ├── figures/                      # Saved visualizations
│   └── reports/                      # Generated reports
│
├── process_data.py                   # Data processing script
├── setup.sh                          # Automated setup (macOS/Linux)
├── setup.ps1                         # Automated setup (Windows)
├── pyproject.toml                    # Project metadata & dependencies (UV)
├── requirements.txt                  # Python dependencies (pip)
├── PROJECT_PLAN.md                   # Detailed project plan
└── README.md                         # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- [uv](https://docs.astral.sh/uv/) - Fast Python package installer (recommended)
  - Or pip as an alternative
- 4GB+ RAM (for processing full dataset)

> **💡 Why UV?**
>
> We recommend using [UV](https://docs.astral.sh/uv/) for this project because it's:
> - **⚡ 10-100x faster** than pip for dependency resolution and installation
> - **🎯 Simple** - one command (`uv sync`) to create venv and install everything
> - **🔒 Reliable** - deterministic installs with lock files
> - **🚀 Modern** - built in Rust, designed for Python package management
>
> UV is developed by Astral (creators of Ruff) and is becoming the standard for modern Python projects.

### Installation

#### ⚡ Automated Setup (Easiest!)

We provide setup scripts that automate the entire installation process:

**macOS/Linux:**
```bash
./setup.sh
```

**Windows PowerShell:**
```powershell
.\setup.ps1
```

These scripts will:
- Install UV (if not already installed)
- Create a virtual environment
- Install all dependencies

---

#### 🔧 Manual Setup with UV (Recommended - Much Faster!)

1. **Install UV if you haven't already**

```bash
# On macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# On Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Or with pip
pip install uv
```

2. **Navigate to the project directory**

```bash
cd singapore_career_pulse
```

3. **Create virtual environment and install dependencies (one command!)**

```bash
# UV automatically creates a venv and installs all dependencies
uv sync
```

That's it! UV will create a `.venv` folder and install everything.

4. **Activate the virtual environment**

```bash
# On macOS/Linux
source .venv/bin/activate

# On Windows
.venv\Scripts\activate
```

#### Using pip (Alternative)

<details>
<summary>Click to expand pip installation instructions</summary>

1. **Navigate to the project directory**

```bash
cd singapore_career_pulse
```

2. **Create a virtual environment**

```bash
python -m venv venv

# On macOS/Linux
source venv/bin/activate

# On Windows
venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

</details>

### Running the Project

> **Note**: If using UV, you can run Python commands directly with `uv run` without activating the venv:
> ```bash
> uv run python process_data.py
> uv run streamlit run streamlit_app/app.py
> ```

#### Step 1: Process the Data

First, run the data processing pipeline to clean and prepare the dataset:

```bash
# With UV (no need to activate venv)
uv run python process_data.py

# Or with activated venv
python process_data.py
```

You'll be prompted to choose between:
- **Sample mode** (100k records) - Fast, good for testing (~2 minutes)
- **Full dataset** (1M+ records) - Complete analysis (~10-15 minutes)

This will create `data/cleaned_job_data.csv` with all engineered features.

#### Step 2: Launch the Dashboard

```bash
# With UV
uv run streamlit run streamlit_app/app.py

# Or with activated venv
streamlit run streamlit_app/app.py
```

The dashboard will automatically open in your browser at `http://localhost:8501`

#### Step 3: Explore the Notebooks (Optional)

To run the Jupyter notebooks:

```bash
# With UV
uv run jupyter notebook notebooks/01_data_processing_and_eda.ipynb

# Or with activated venv
jupyter notebook notebooks/01_data_processing_and_eda.ipynb
```

## 📊 Dashboard Features

### 🏠 Main Dashboard

- **Key Metrics Cards**: Total jobs, companies, median salary, average experience
- **Interactive Filters**: Industry, experience, position level, salary range, employment type
- **Real-time Updates**: All visualizations update based on filter selections

### 📑 Five Analysis Tabs

#### 1. 🏭 Industry Overview
- Industry distribution bar chart
- Employment type breakdown
- Position level distribution
- Top industries, competitive sectors, vacancy insights

#### 2. 💰 Salary Analysis
- Salary distribution histogram
- Salary statistics (mean, median, percentiles)
- Top industries by salary
- Salary vs experience scatter plot with trendline

#### 3. 📊 Market Dynamics
- Views vs applications analysis
- Application rate metrics
- Hard-to-fill roles identification
- Reposting patterns

#### 4. 🎓 Skills & Experience
- Experience level distribution
- Salary by experience level
- Top job titles
- Skills demand analysis

#### 5. 🎯 Key Insights
- Executive summary
- Top industries and salaries
- Recommendations for job seekers, employers, and policymakers
- Data export functionality

## 🎓 Educational Value

This project demonstrates the following EDA techniques:

### Data Loading & Inspection
- Efficient loading of large datasets
- Data profiling with `.info()`, `.describe()`, `.head()`
- Missing value analysis

### Data Cleaning
- JSON parsing for nested structures
- Data type conversion
- Missing value strategies (imputation, filtering)
- Outlier detection using IQR method
- Text cleaning and standardization

### Feature Engineering
- Derived metrics (salary midpoint, application rate)
- Categorical binning (experience levels)
- Text feature extraction (urgency flags, remote indicators)
- Time-based features (posting trends, repost analysis)

### Statistical Analysis
- Descriptive statistics
- Correlation analysis
- Distribution analysis (histograms, KDE)
- Group comparisons

### Visualization Techniques
- **Univariate**: Histograms, box plots, violin plots
- **Bivariate**: Scatter plots with regression, grouped bar charts
- **Multivariate**: Correlation heatmaps, pair plots
- **Interactive**: Plotly charts with hover, zoom, filter

### Dashboard Development
- Streamlit layout and components
- State management and caching
- Interactive filters and real-time updates
- Responsive design

## 📈 Key Findings

Based on the analysis of Singapore's job market data:

### Market Overview
- **1M+ job postings** analyzed from 2023
- **10,000+ unique companies** hiring
- **40+ industry categories** represented

### Salary Insights
- Median monthly salary: ~SGD 4,000-5,000
- Top-paying industries: IT, Finance, Professional Services
- Experience premium: Each year adds ~SGD 200-300 to salary

### Competition Metrics
- Average application rate: 5-10%
- High-demand sectors show lower competition
- 15-20% of jobs are reposted (hard-to-fill)

### Hiring Trends
- Permanent positions dominate (60-70%)
- Executive and Senior Executive most common levels
- 30-40% of postings through recruitment agencies

## 🛠️ Technical Stack

### Core Libraries
- **pandas** 2.0+ - Data manipulation
- **numpy** 1.24+ - Numerical operations
- **matplotlib** 3.7+ - Static visualizations
- **seaborn** 0.12+ - Statistical visualizations
- **plotly** 5.14+ - Interactive charts

### Dashboard
- **streamlit** 1.24+ - Web application framework

### Analysis
- **jupyter** - Interactive notebooks
- **wordcloud** - Text visualization
- **scikit-learn** - ML algorithms (optional)

## 📚 Documentation

- **[DATA_CATALOG.md](DATA_CATALOG.md)** - Complete data dictionary with all fields
- **[PROJECT_PLAN.md](PROJECT_PLAN.md)** - Detailed project planning document
- **Jupyter Notebooks** - Step-by-step analysis with comments

## 🤝 Contributing

This is an educational project. Feel free to:
- Extend the analysis with new visualizations
- Add machine learning models (salary prediction, job classification)
- Improve the dashboard UI/UX
- Add more interactive features

## 📄 License

This project is for educational purposes. The data is sourced from Singapore's MyCareersFuture portal.

## 🙏 Acknowledgments

- **Data Source**: MyCareersFuture (MCF) Portal - Singapore Government
- **Inspiration**: Modern data analytics and storytelling practices
- **Purpose**: Educational demonstration of EDA techniques

## 📞 Contact & Support

For questions or feedback:
- Review the documentation in `PROJECT_PLAN.md`
- Check the data catalog in `DATA_CATALOG.md`
- Explore the Jupyter notebooks for detailed analysis

## 🎯 Learning Outcomes

After completing this project, you will understand:

1. ✅ How to handle large datasets efficiently
2. ✅ Data cleaning and preprocessing best practices
3. ✅ Feature engineering for insights
4. ✅ Creating effective visualizations
5. ✅ Building interactive dashboards
6. ✅ Deriving actionable insights from data
7. ✅ Presenting data stories to stakeholders

---

## 🚀 Next Steps

### For Students
1. Run the complete pipeline end-to-end
2. Experiment with different filters and visualizations
3. Modify the code to add new features
4. Present findings to peers

### For Instructors
1. Use this as a template for teaching EDA
2. Modify datasets for different domains
3. Add assessment questions based on findings
4. Encourage students to extend the project

### Advanced Extensions
1. **Machine Learning**: Build salary prediction model
2. **NLP**: Analyze job descriptions for skills extraction
3. **Time Series**: Forecast job market trends
4. **Recommendation System**: Job-candidate matching
5. **API Integration**: Real-time data updates

---

**Built with ❤️ for learning and exploring data**

*Last updated: October 31, 2025*
