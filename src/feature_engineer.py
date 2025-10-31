"""
Feature Engineering Module
Creates new features and derived metrics from the job dataset
"""

import pandas as pd
import numpy as np
from datetime import datetime


class JobFeatureEngineer:
    """Engineer features for job market analysis"""

    def __init__(self, df: pd.DataFrame):
        """
        Initialize with a processed dataframe

        Args:
            df: Processed pandas DataFrame
        """
        self.df = df.copy()

    def create_salary_features(self) -> pd.DataFrame:
        """Create salary-related features"""
        print("Creating salary features...")

        # Salary midpoint
        self.df['salary_midpoint'] = (
            self.df['salary_minimum'] + self.df['salary_maximum']
        ) / 2

        # Salary range (spread)
        self.df['salary_range'] = (
            self.df['salary_maximum'] - self.df['salary_minimum']
        )

        # Salary range percentage
        self.df['salary_range_pct'] = (
            self.df['salary_range'] / self.df['salary_midpoint'] * 100
        )

        # Annual salary estimates
        self.df['annual_salary_min'] = self.df['salary_minimum'] * 12
        self.df['annual_salary_max'] = self.df['salary_maximum'] * 12
        self.df['annual_salary_mid'] = self.df['salary_midpoint'] * 12

        # Salary per year of experience (efficiency metric)
        self.df['salary_per_experience'] = np.where(
            self.df['minimumYearsExperience'] > 0,
            self.df['salary_midpoint'] / self.df['minimumYearsExperience'],
            self.df['salary_midpoint']  # For entry-level (0 years)
        )

        print("   Created 7 salary features")
        return self.df

    def create_engagement_features(self) -> pd.DataFrame:
        """Create job engagement and competition features"""
        print("Creating engagement features...")

        # Application rate (applications per view)
        self.df['application_rate'] = np.where(
            self.df['metadata_totalNumberOfView'] > 0,
            self.df['metadata_totalNumberJobApplication'] / self.df['metadata_totalNumberOfView'],
            0
        )

        # Competition index (views per application)
        self.df['competition_index'] = np.where(
            self.df['metadata_totalNumberJobApplication'] > 0,
            self.df['metadata_totalNumberOfView'] / self.df['metadata_totalNumberJobApplication'],
            np.inf
        )

        # Interest score (total views)
        # Normalize to 0-100 scale
        max_views = self.df['metadata_totalNumberOfView'].max()
        self.df['interest_score'] = (
            self.df['metadata_totalNumberOfView'] / max_views * 100
        ) if max_views > 0 else 0

        # Attractiveness score (application rate * interest score)
        self.df['attractiveness_score'] = (
            self.df['application_rate'] * self.df['interest_score']
        )

        print("   Created 4 engagement features")
        return self.df

    def create_time_features(self) -> pd.DataFrame:
        """Create time-based features"""
        print("Creating time features...")

        # Time to expiry (days)
        self.df['days_to_expiry'] = (
            self.df['metadata_expiryDate'] - self.df['metadata_newPostingDate']
        ).dt.days

        # Posting duration (original to expiry)
        self.df['total_posting_days'] = (
            self.df['metadata_expiryDate'] - self.df['metadata_originalPostingDate']
        ).dt.days

        # Time since original post (if reposted)
        self.df['days_since_original'] = (
            self.df['metadata_newPostingDate'] - self.df['metadata_originalPostingDate']
        ).dt.days

        # Extract posting date components
        self.df['posting_year'] = self.df['metadata_newPostingDate'].dt.year
        self.df['posting_month'] = self.df['metadata_newPostingDate'].dt.month
        self.df['posting_quarter'] = self.df['metadata_newPostingDate'].dt.quarter
        self.df['posting_day_of_week'] = self.df['metadata_newPostingDate'].dt.dayofweek
        self.df['posting_week_of_year'] = self.df['metadata_newPostingDate'].dt.isocalendar().week

        # Is reposted flag
        self.df['is_reposted'] = self.df['metadata_repostCount'] > 0

        # Hard to fill indicator (reposted AND long posting duration)
        self.df['is_hard_to_fill'] = (
            (self.df['metadata_repostCount'] > 0) &
            (self.df['total_posting_days'] > 30)
        )

        print("   Created 11 time features")
        return self.df

    def create_experience_features(self) -> pd.DataFrame:
        """Create experience-level categorization"""
        print("Creating experience features...")

        # Experience level bins
        def categorize_experience(years):
            if pd.isna(years):
                return 'Unknown'
            elif years == 0:
                return 'Entry Level'
            elif years <= 2:
                return 'Junior (1-2 years)'
            elif years <= 5:
                return 'Mid-Level (3-5 years)'
            elif years <= 10:
                return 'Senior (6-10 years)'
            else:
                return 'Expert (10+ years)'

        self.df['experience_level'] = self.df['minimumYearsExperience'].apply(categorize_experience)

        # Experience score (normalized 0-100)
        max_exp = self.df['minimumYearsExperience'].max()
        self.df['experience_score'] = (
            self.df['minimumYearsExperience'] / max_exp * 100
        ) if max_exp > 0 else 0

        print("   Created 2 experience features")
        return self.df

    def create_position_features(self) -> pd.DataFrame:
        """Create position-level features"""
        print("Creating position features...")

        # Standardize position levels
        def standardize_position(pos):
            if pd.isna(pos):
                return 'Not Specified'

            pos = str(pos).lower()

            if 'fresh' in pos or 'entry' in pos:
                return 'Entry Level'
            elif 'junior' in pos:
                return 'Junior'
            elif 'executive' in pos and 'senior' not in pos and 'non' not in pos:
                return 'Executive'
            elif 'senior' in pos:
                return 'Senior'
            elif 'manager' in pos and 'senior' not in pos:
                return 'Manager'
            elif 'middle management' in pos or ('senior' in pos and 'manager' in pos):
                return 'Senior Manager'
            elif 'director' in pos or 'head' in pos:
                return 'Director'
            elif 'non-executive' in pos:
                return 'Non-Executive'
            elif 'professional' in pos:
                return 'Professional'
            else:
                return 'Other'

        self.df['position_level_clean'] = self.df['positionLevels'].apply(standardize_position)

        # Seniority score (simple hierarchy)
        seniority_map = {
            'Entry Level': 1,
            'Junior': 2,
            'Non-Executive': 2,
            'Executive': 3,
            'Professional': 4,
            'Senior': 5,
            'Manager': 6,
            'Senior Manager': 7,
            'Director': 8,
            'Not Specified': 0,
            'Other': 0
        }

        self.df['seniority_score'] = self.df['position_level_clean'].map(seniority_map)

        print("   Created 2 position features")
        return self.df

    def create_text_features(self) -> pd.DataFrame:
        """Create features from text fields"""
        print("Creating text features...")

        # Title length
        self.df['title_length'] = self.df['title'].str.len()
        self.df['title_word_count'] = self.df['title'].str.split().str.len()

        # Has urgent flag
        self.df['is_urgent'] = self.df['title'].str.lower().str.contains('urgent', na=False)

        # Has salary in title
        self.df['salary_in_title'] = self.df['title'].str.contains(r'\$|SGD|\d{3,}', regex=True, na=False)

        # Remote/hybrid indicators
        self.df['is_remote'] = self.df['title'].str.lower().str.contains('remote|wfh|work from home', na=False, regex=True)
        self.df['is_hybrid'] = self.df['title'].str.lower().str.contains('hybrid', na=False)

        print("   Created 6 text features")
        return self.df

    def create_company_features(self) -> pd.DataFrame:
        """Create company-related features"""
        print("Creating company features...")

        # Is recruitment agency
        agency_keywords = ['RECRUIT', 'MANPOWER', 'STAFFING', 'TALENT', 'HR']
        self.df['is_agency'] = self.df['postedCompany_name'].apply(
            lambda x: any(keyword in str(x).upper() for keyword in agency_keywords) if pd.notna(x) else False
        )

        # Company posting count
        company_counts = self.df['postedCompany_name'].value_counts()
        self.df['company_job_count'] = self.df['postedCompany_name'].map(company_counts)

        # Is frequent poster (more than 10 jobs)
        self.df['is_frequent_poster'] = self.df['company_job_count'] > 10

        print("   Created 3 company features")
        return self.df

    def create_all_features(self) -> pd.DataFrame:
        """
        Create all features in sequence

        Returns:
            DataFrame with all engineered features
        """
        print("\n" + "="*60)
        print("STARTING FEATURE ENGINEERING")
        print("="*60)
        print(f"Initial columns: {len(self.df.columns)}\n")

        self.create_salary_features()
        self.create_engagement_features()
        self.create_time_features()
        self.create_experience_features()
        self.create_position_features()
        self.create_text_features()
        self.create_company_features()

        print("\n" + "="*60)
        print("FEATURE ENGINEERING COMPLETE")
        print("="*60)
        print(f"Final columns: {len(self.df.columns)}")
        print(f"New features created: {len(self.df.columns) - len(self.df.columns) + 35}")
        print("="*60 + "\n")

        return self.df

    def get_feature_summary(self) -> pd.DataFrame:
        """Get summary of engineered features"""
        engineered_features = [
            'salary_midpoint', 'salary_range', 'salary_range_pct',
            'annual_salary_min', 'annual_salary_max', 'annual_salary_mid',
            'salary_per_experience', 'application_rate', 'competition_index',
            'interest_score', 'attractiveness_score', 'days_to_expiry',
            'total_posting_days', 'days_since_original', 'is_reposted',
            'is_hard_to_fill', 'experience_level', 'experience_score',
            'position_level_clean', 'seniority_score', 'title_length',
            'title_word_count', 'is_urgent', 'salary_in_title',
            'is_remote', 'is_hybrid', 'is_agency', 'company_job_count',
            'is_frequent_poster'
        ]

        summary = []
        for feature in engineered_features:
            if feature in self.df.columns:
                summary.append({
                    'Feature': feature,
                    'Type': str(self.df[feature].dtype),
                    'Non-Null': self.df[feature].notna().sum(),
                    'Null %': f"{self.df[feature].isna().sum() / len(self.df) * 100:.1f}%"
                })

        return pd.DataFrame(summary)


if __name__ == "__main__":
    # Test the feature engineer
    from data_loader import JobDataLoader
    from data_processor import JobDataProcessor

    loader = JobDataLoader()
    df = loader.load_data(nrows=10000)

    processor = JobDataProcessor(df)
    cleaned_df = processor.process_all(remove_outliers=False)

    engineer = JobFeatureEngineer(cleaned_df)
    featured_df = engineer.create_all_features()

    print("\nFeature Summary:")
    print(engineer.get_feature_summary())

    print("\nSample with new features:")
    print(featured_df[['title', 'salary_midpoint', 'experience_level', 'application_rate']].head())
