"""
Data Processor Module
Handles data cleaning, JSON parsing, and preprocessing
"""

import pandas as pd
import numpy as np
import json
from typing import List, Dict


class JobDataProcessor:
    """Clean and preprocess the Singapore job dataset"""

    def __init__(self, df: pd.DataFrame):
        """
        Initialize with a dataframe

        Args:
            df: Raw pandas DataFrame
        """
        self.df = df.copy()
        self.original_shape = df.shape

    def parse_categories(self) -> pd.DataFrame:
        """
        Parse the JSON categories field and extract primary category

        Returns:
            DataFrame with new columns
        """
        print("Parsing categories JSON field...")

        def extract_categories(cat_str):
            """Extract category information from JSON string"""
            if pd.isna(cat_str):
                return None, None, 0

            try:
                categories = json.loads(cat_str)
                if not categories or len(categories) == 0:
                    return None, None, 0

                # Primary category is the first one
                primary = categories[0].get('category', None)

                # All categories as a list
                all_cats = [c.get('category') for c in categories if 'category' in c]

                return primary, all_cats, len(categories)

            except (json.JSONDecodeError, TypeError, AttributeError):
                return None, None, 0

        # Apply extraction
        category_data = self.df['categories'].apply(extract_categories)

        self.df['primary_category'] = category_data.apply(lambda x: x[0])
        self.df['all_categories'] = category_data.apply(lambda x: x[1])
        self.df['num_categories'] = category_data.apply(lambda x: x[2])

        print(f"   Extracted {self.df['primary_category'].notna().sum():,} primary categories")
        print(f"   Found {self.df['primary_category'].nunique()} unique categories")

        return self.df

    def convert_data_types(self) -> pd.DataFrame:
        """Convert columns to appropriate data types"""
        print("Converting data types...")

        # Date columns
        date_cols = ['metadata_expiryDate', 'metadata_newPostingDate', 'metadata_originalPostingDate']
        for col in date_cols:
            if col in self.df.columns:
                self.df[col] = pd.to_datetime(self.df[col], errors='coerce')

        # Boolean columns
        if 'metadata_isPostedOnBehalf' in self.df.columns:
            self.df['metadata_isPostedOnBehalf'] = self.df['metadata_isPostedOnBehalf'].map({
                'TRUE': True, 'FALSE': False, True: True, False: False
            })

        # Numeric columns
        numeric_cols = [
            'minimumYearsExperience', 'numberOfVacancies', 'salary_maximum',
            'salary_minimum', 'metadata_repostCount', 'metadata_totalNumberJobApplication',
            'metadata_totalNumberOfView', 'status_id'
        ]

        for col in numeric_cols:
            if col in self.df.columns:
                self.df[col] = pd.to_numeric(self.df[col], errors='coerce')

        print("   Data types converted")
        return self.df

    def handle_missing_values(self, strategy: Dict[str, str] = None) -> pd.DataFrame:
        """
        Handle missing values based on strategy

        Args:
            strategy: Dictionary mapping column names to strategies ('drop', 'fill_median', 'fill_mode', etc.)

        Returns:
            Processed DataFrame
        """
        print("Handling missing values...")

        initial_rows = len(self.df)

        # Default strategy for critical columns
        if strategy is None:
            strategy = {}

        # Fill occupationId with 0 (assuming 0 means unspecified)
        if 'occupationId' in self.df.columns:
            self.df['occupationId'].fillna(0, inplace=True)

        # Fill salary nulls - we'll keep them as NaN for now and filter in analysis
        # Fill experience with 0 (entry level)
        if 'minimumYearsExperience' in self.df.columns:
            self.df['minimumYearsExperience'].fillna(0, inplace=True)

        # Fill vacancy count with 1 (assume 1 if not specified)
        if 'numberOfVacancies' in self.df.columns:
            self.df['numberOfVacancies'].fillna(1, inplace=True)

        # Fill application and view counts with 0
        if 'metadata_totalNumberJobApplication' in self.df.columns:
            self.df['metadata_totalNumberJobApplication'].fillna(0, inplace=True)
        if 'metadata_totalNumberOfView' in self.df.columns:
            self.df['metadata_totalNumberOfView'].fillna(0, inplace=True)

        # Fill repost count with 0
        if 'metadata_repostCount' in self.df.columns:
            self.df['metadata_repostCount'].fillna(0, inplace=True)

        final_rows = len(self.df)
        print(f"   Handled missing values (rows: {initial_rows:,} ’ {final_rows:,})")

        return self.df

    def remove_outliers(self, columns: List[str] = None, method: str = 'iqr',
                       multiplier: float = 3.0) -> pd.DataFrame:
        """
        Remove outliers using IQR method

        Args:
            columns: List of columns to check for outliers
            method: 'iqr' or 'zscore'
            multiplier: IQR multiplier (1.5 = standard, 3.0 = lenient)

        Returns:
            DataFrame with outliers removed
        """
        print(f"Removing outliers using {method} method...")

        if columns is None:
            columns = ['salary_minimum', 'salary_maximum', 'minimumYearsExperience']

        initial_rows = len(self.df)

        for col in columns:
            if col not in self.df.columns:
                continue

            if method == 'iqr':
                Q1 = self.df[col].quantile(0.25)
                Q3 = self.df[col].quantile(0.75)
                IQR = Q3 - Q1

                lower_bound = Q1 - multiplier * IQR
                upper_bound = Q3 + multiplier * IQR

                before = len(self.df)
                self.df = self.df[
                    (self.df[col] >= lower_bound) & (self.df[col] <= upper_bound) | self.df[col].isna()
                ]
                after = len(self.df)

                if before != after:
                    print(f"   {col}: removed {before - after:,} outliers (bounds: {lower_bound:.0f} - {upper_bound:.0f})")

            elif method == 'zscore':
                z_scores = np.abs((self.df[col] - self.df[col].mean()) / self.df[col].std())
                self.df = self.df[(z_scores < multiplier) | self.df[col].isna()]

        final_rows = len(self.df)
        print(f"   Total rows: {initial_rows:,} ’ {final_rows:,} (removed {initial_rows - final_rows:,})")

        return self.df

    def clean_text_fields(self) -> pd.DataFrame:
        """Clean text fields (title, company name, etc.)"""
        print("Cleaning text fields...")

        # Clean title
        if 'title' in self.df.columns:
            self.df['title'] = self.df['title'].str.strip()
            self.df['title'] = self.df['title'].str.replace(r'\s+', ' ', regex=True)

        # Clean company name
        if 'postedCompany_name' in self.df.columns:
            self.df['postedCompany_name'] = self.df['postedCompany_name'].str.strip()
            self.df['postedCompany_name'] = self.df['postedCompany_name'].str.upper()

        # Clean employment type
        if 'employmentTypes' in self.df.columns:
            self.df['employmentTypes'] = self.df['employmentTypes'].str.strip()

        # Clean position levels
        if 'positionLevels' in self.df.columns:
            self.df['positionLevels'] = self.df['positionLevels'].str.strip()

        print("   Text fields cleaned")
        return self.df

    def process_all(self, remove_outliers: bool = True) -> pd.DataFrame:
        """
        Run all processing steps in sequence

        Args:
            remove_outliers: Whether to remove outliers (set False to keep all data)

        Returns:
            Fully processed DataFrame
        """
        print("\n" + "="*60)
        print("STARTING DATA PROCESSING PIPELINE")
        print("="*60)
        print(f"Initial shape: {self.original_shape[0]:,} rows × {self.original_shape[1]} columns\n")

        self.parse_categories()
        self.convert_data_types()
        self.handle_missing_values()
        self.clean_text_fields()

        if remove_outliers:
            self.remove_outliers(multiplier=3.0)  # Lenient outlier removal

        print("\n" + "="*60)
        print("PROCESSING COMPLETE")
        print("="*60)
        print(f"Final shape: {self.df.shape[0]:,} rows × {self.df.shape[1]} columns")
        print(f"Rows retained: {len(self.df) / self.original_shape[0] * 100:.1f}%")
        print("="*60 + "\n")

        return self.df

    def get_processed_data(self) -> pd.DataFrame:
        """Return the processed DataFrame"""
        return self.df


if __name__ == "__main__":
    # Test the processor
    from data_loader import JobDataLoader

    loader = JobDataLoader()
    df = loader.load_data(nrows=10000)

    processor = JobDataProcessor(df)
    cleaned_df = processor.process_all()

    print("\nProcessed data sample:")
    print(cleaned_df[['title', 'primary_category', 'salary_minimum', 'salary_maximum']].head(10))
