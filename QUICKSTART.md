# 🚀 Quick Start Guide
## Singapore Career Pulse Dashboard

### ⚡ 3-Minute Setup with UV (Recommended)

#### Step 1: Install UV & Dependencies (30 seconds)

```bash
# Install UV (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh  # macOS/Linux
# or
pip install uv  # Alternative

# Install all dependencies
uv sync
```

#### Step 2: Process Data (2-3 minutes)

```bash
uv run python process_data.py
```

**Choose option:**
- Press `y` for sample (100k records) - **Recommended for first run**
- Press `n` for full dataset (1M+ records)

#### Step 3: Launch Dashboard (30 seconds)

```bash
uv run streamlit run streamlit_app/app.py
```

Dashboard opens at: `http://localhost:8501`

---

### 📦 Alternative: Traditional pip Setup (5 minutes)

<details>
<summary>Click to expand pip instructions</summary>

#### Step 1: Install Dependencies (1 minute)

```bash
# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

#### Step 2: Process Data (2-3 minutes)

```bash
python process_data.py
```

#### Step 3: Launch Dashboard (30 seconds)

```bash
streamlit run streamlit_app/app.py
```

</details>

---

## 📊 What You'll See

### Interactive Dashboard with 5 Tabs:

1. **🏭 Industry Overview** - Market composition and trends
2. **💰 Salary Analysis** - Compensation insights and benchmarks
3. **📊 Market Dynamics** - Competition and engagement metrics
4. **🎓 Skills & Experience** - Requirements and demand
5. **🎯 Key Insights** - Summary and recommendations

### Filters Available:
- Industry category
- Experience level
- Position level
- Salary range
- Employment type

---

## 🎓 For Teaching

### Demo Flow (15 minutes)

**Minutes 0-3: Introduction**
- Show the raw CSV in a text editor (huge file!)
- Explain the data source and size

**Minutes 3-7: Data Processing**
- Run `python process_data.py` live
- Explain what's happening at each step
- Show before/after data quality

**Minutes 7-12: Dashboard Tour**
- Launch Streamlit dashboard
- Walk through each tab
- Demonstrate filters
- Show insights

**Minutes 12-15: Code Deep Dive**
- Open `src/data_processor.py`
- Show 2-3 EDA techniques
- Explain visualization choices

### Key Teaching Points

1. **Data Loading**: Handling large datasets with sampling
2. **Data Cleaning**: JSON parsing, missing values, outliers
3. **Feature Engineering**: Creating derived metrics
4. **Visualization**: Choosing the right chart type
5. **Storytelling**: Structuring insights

---

## 🎯 Learning Objectives

Students will learn to:
- ✅ Load and explore large datasets
- ✅ Clean messy real-world data
- ✅ Engineer meaningful features
- ✅ Create compelling visualizations
- ✅ Build interactive dashboards
- ✅ Derive actionable insights

---

## 🔧 Troubleshooting

### Data file not found
```bash
# Make sure SGJobData.csv is in the data/ folder
ls data/SGJobData.csv
```

### Module not found
```bash
# With UV
uv sync

# Or with pip
pip install -r requirements.txt
```

### Dashboard won't start
```bash
# Check if another instance is running
# Try a different port

# With UV
uv run streamlit run streamlit_app/app.py --server.port 8502

# Or regular
streamlit run streamlit_app/app.py --server.port 8502
```

### Out of memory
```bash
# Use sample mode instead of full dataset
# When prompted, press 'y' for sample
```

---

## 📝 Assignment Ideas

### Beginner (1-2 hours)
1. Run the full pipeline
2. Explore the dashboard
3. Write 5 insights you discovered
4. Modify one visualization color scheme

### Intermediate (3-5 hours)
1. Add a new feature to the data
2. Create a new visualization
3. Add a new tab to the dashboard
4. Write a 1-page analysis report

### Advanced (1-2 days)
1. Build a salary prediction model
2. Perform text analysis on job titles
3. Create a job recommendation system
4. Add real-time data updates

---

## 💡 Tips for Success

1. **Start with Sample**: Use sample mode first to understand the pipeline
2. **Read the Logs**: Processing script shows what's happening
3. **Experiment**: Try different filters in the dashboard
4. **Check the Code**: All modules are well-documented
5. **Use the Notebook**: Jupyter notebook has detailed analysis

---

## 🎬 Next Steps

After completing the quick start:

1. **Explore the Code**
   - `src/data_loader.py` - Data loading
   - `src/data_processor.py` - Cleaning
   - `src/feature_engineer.py` - Features
   - `streamlit_app/app.py` - Dashboard

2. **Read the Docs**
   - `PROJECT_PLAN.md` - Full project plan
   - `DATA_CATALOG.md` - Data dictionary
   - `README.md` - Complete documentation

3. **Try the Notebook**
   - `notebooks/01_data_processing_and_eda.ipynb`

4. **Extend the Project**
   - Add new features
   - Create new visualizations
   - Build ML models

---

**Ready to explore Singapore's job market? Let's go! 🚀**
