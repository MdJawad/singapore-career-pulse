# Singapore Job Market Dataset - Data Catalog

## Dataset Overview

**Dataset Name:** SGJobData.csv
**Source:** MyCareersFuture (MCF) Portal - Singapore
**File Size:** 266.6 MB
**Total Records:** 1,048,853 job postings
**Time Period:** 2023
**Last Updated:** 2023
**Format:** CSV (Comma-Separated Values)

## Description

This dataset contains comprehensive job posting information from Singapore's national job portal, MyCareersFuture (MCF). It captures detailed information about job opportunities across various industries, including job characteristics, salary ranges, company information, posting metadata, and engagement metrics. The dataset provides valuable insights into Singapore's employment landscape, hiring trends, and labor market dynamics.

## Use Cases

- **Labor Market Analysis:** Analyze hiring trends, in-demand skills, and salary benchmarks across industries
- **Career Planning:** Research salary expectations and job requirements for specific roles
- **Talent Intelligence:** Understand competitive landscape for recruitment and talent acquisition
- **Economic Research:** Study employment patterns and sector growth in Singapore
- **Data Science Projects:** Build predictive models for job recommendations, salary estimation, or application success rates
- **Business Intelligence:** Identify hiring patterns and workforce demand in specific sectors

## Data Schema

### Job Classification

| Field Name | Data Type | Description | Example Values |
|------------|-----------|-------------|----------------|
| `categories` | JSON Array | Job categories/industries (can have multiple categories per job) | `[{"id":21,"category":"Information Technology"}]` |
| `employmentTypes` | String | Type of employment contract | Permanent, Full Time, Part Time, Contract |
| `positionLevels` | String | Seniority/experience level of the position | Executive, Senior Executive, Manager, Fresh/entry level, Junior Executive, Professional, Middle Management, Non-executive |
| `occupationId` | Integer | Standardized occupation classification identifier | Numeric ID or empty |

### Job Details

| Field Name | Data Type | Description | Example Values |
|------------|-----------|-------------|----------------|
| `title` | String | Job posting title | "Software Engineer (Fab Support)", "Senior .NET Developer" |
| `postedCompany_name` | String | Name of the company posting the job | TRUST RECRUIT PTE. LTD., WORKSTONE PTE. LTD. |
| `minimumYearsExperience` | Integer | Minimum years of experience required | 0-15+ |
| `numberOfVacancies` | Integer | Number of open positions for this job posting | 1-10+ |

### Compensation

| Field Name | Data Type | Description | Example Values |
|------------|-----------|-------------|----------------|
| `salary_minimum` | Float | Minimum salary offered (in SGD) | 1800, 2000, 3000 |
| `salary_maximum` | Float | Maximum salary offered (in SGD) | 2800, 5500, 16000 |
| `salary_type` | String | Salary payment frequency | Monthly |

### Posting Metadata

| Field Name | Data Type | Description | Example Values |
|------------|-----------|-------------|----------------|
| `metadata_jobPostId` | String | Unique identifier for the job posting | MCF-2023-0252866 |
| `metadata_originalPostingDate` | Date | Date when job was first posted | 2023-03-30, 2023-04-08 |
| `metadata_newPostingDate` | Date | Date of most recent posting/update | 2023-04-08, 2023-04-12 |
| `metadata_expiryDate` | Date | Date when job posting expires | 2023-05-08, 2023-05-12 |
| `metadata_repostCount` | Integer | Number of times the job has been reposted | 0, 1, 2 |
| `metadata_isPostedOnBehalf` | Boolean | Whether posted by a recruitment agency on behalf of employer | TRUE, FALSE |

### Engagement Metrics

| Field Name | Data Type | Description | Example Values |
|------------|-----------|-------------|----------------|
| `metadata_totalNumberJobApplication` | Integer | Total number of applications received | 0-70+ |
| `metadata_totalNumberOfView` | Integer | Total number of times the posting was viewed | 45-500+ |

### Status

| Field Name | Data Type | Description | Example Values |
|------------|-----------|-------------|----------------|
| `status_id` | Integer | Numeric status identifier | 0, 1 |
| `status_jobStatus` | String | Current status of the job posting | Closed, Open |

## Data Characteristics

### Coverage
- **Industries:** 40+ categories including Information Technology, Engineering, Finance, Healthcare, F&B, Manufacturing, Professional Services, and more
- **Salary Range:** SGD 1,800 to SGD 16,000+ monthly
- **Experience Levels:** Entry-level to Senior Management positions
- **Company Types:** Local SMEs, MNCs, government-linked companies, and recruitment agencies

### Data Quality Notes

1. **JSON Fields:** The `categories` field contains JSON-formatted arrays that require parsing
2. **Missing Values:** Some fields like `occupationId` may be empty for certain records
3. **Salary Data:** All salary figures are in Singapore Dollars (SGD) with monthly frequency
4. **Status:** Sample data shows primarily "Closed" job postings, indicating historical data
5. **Multiple Categories:** Jobs can be tagged with multiple industry categories

### Notable Patterns

- Recruitment agencies frequently post on behalf of employers
- Popular position levels: Executive, Senior Executive, and Manager roles
- IT sector shows significant representation in the dataset
- Repost counts indicate competitive or hard-to-fill positions
- View-to-application ratios can indicate job attractiveness

## Industry Categories Reference

Based on the sample data, the dataset includes but is not limited to:

- Accounting / Auditing / Taxation
- Admin / Secretarial
- Advertising / Media
- Architecture / Interior Design
- Banking and Finance
- Building and Construction
- Consulting
- Customer Service
- Design
- Engineering
- Environment / Health
- Events / Promotions
- F&B (Food & Beverage)
- General Management
- General Work
- Information Technology
- Logistics / Supply Chain
- Manufacturing
- Marketing / Public Relations
- Professional Services
- Purchasing / Merchandising
- Real Estate / Property Management
- Repair and Maintenance
- Risk Management
- Sales / Retail
- Sciences / Laboratory / R&D
- Security and Investigation
- Telecommunications
- Wholesale Trade
- Precision Engineering
- Others

## Technical Specifications

**File Format:** UTF-8 encoded CSV
**Delimiter:** Comma (,)
**Header Row:** Yes (Line 1)
**Special Characters:** JSON arrays within fields are properly escaped
**Date Format:** YYYY-MM-DD
**Boolean Format:** TRUE/FALSE (uppercase)

## Data Access & Loading

Due to the large file size (266.6 MB), consider the following when working with this dataset:

```python
# Python - Using pandas with chunking
import pandas as pd

# Load in chunks for memory efficiency
chunk_size = 10000
chunks = []
for chunk in pd.read_csv('SGJobData.csv', chunksize=chunk_size):
    chunks.append(chunk)
df = pd.concat(chunks, ignore_index=True)

# Or load specific columns only
df = pd.read_csv('SGJobData.csv', usecols=['title', 'salary_minimum', 'salary_maximum', 'categories'])
```

```r
# R - Using data.table for efficient loading
library(data.table)
job_data <- fread("SGJobData.csv")
```

## License & Attribution

**Source:** MyCareersFuture (MCF) Portal - Singapore Government
**Intended Use:** Research, Analysis, Educational purposes
**Attribution:** Please cite the source as MyCareersFuture Portal when using this dataset

## Contact & Support

For questions about this dataset or data catalog, please contact the data steward or repository administrator.

---

**Version:** 1.0
**Catalog Created:** 2025-10-31
**Catalog Author:** Data Analyst
