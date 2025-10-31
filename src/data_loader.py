"""
Data Loader Module
Handles loading and initial inspection of the Singapore Job Data
"""

import pandas as pd
import numpy as np
from pathlib import Path


class JobDataLoader:
    """Efficiently load and manage the Singapore job dataset"""

    def __init__(self, data_path: str = None):
        """
        Initialize the data loader

        Args:
            data_path: Path to the CSV file. If None, uses default location.
        """
        if data_path is None:
            # Default to data folder in project root
            self.data_path = Path(__file__).parent.parent / "data" / "SGJobData.csv"
        else:
            self.data_path = Path(data_path)

        self.df = None

    def load_data(self, nrows: int = None, sample: bool = False, sample_size: int = 10000):
        """
        Load the dataset with options for sampling

        Args:
            nrows: Number of rows to load (for testing). None loads all.
            sample: Whether to randomly sample the data
            sample_size: Number of rows to sample if sample=True

        Returns:
            pandas DataFrame
        """
        print(f"Loading data from: {self.data_path}")

        if sample and nrows is None:
            # Load and sample randomly for faster prototyping
            # First, count total rows
            total_rows = sum(1 for _ in open(self.data_path)) - 1  # Subtract header
            skip_idx = np.random.choice(range(1, total_rows + 1),
                                       size=total_rows - sample_size,
                                       replace=False)
            self.df = pd.read_csv(self.data_path, skiprows=skip_idx)
            print(f"Sampled {len(self.df):,} rows from {total_rows:,} total rows")
        else:
            # Regular load
            self.df = pd.read_csv(self.data_path, nrows=nrows)
            print(f"Loaded {len(self.df):,} rows")

        return self.df

    def get_data_info(self):
        """Print comprehensive data information"""
        if self.df is None:
            print("No data loaded. Call load_data() first.")
            return

        print("\n" + "="*60)
        print("DATASET OVERVIEW")
        print("="*60)
        print(f"Shape: {self.df.shape[0]:,} rows × {self.df.shape[1]} columns")
        print(f"Memory Usage: {self.df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
        print("\n" + "-"*60)
        print("COLUMN INFORMATION")
        print("-"*60)
        print(self.df.dtypes)
        print("\n" + "-"*60)
        print("MISSING VALUES")
        print("-"*60)
        missing = self.df.isnull().sum()
        missing_pct = (missing / len(self.df) * 100).round(2)
        missing_df = pd.DataFrame({
            'Missing Count': missing,
            'Percentage': missing_pct
        })
        print(missing_df[missing_df['Missing Count'] > 0].sort_values('Missing Count', ascending=False))

        print("\n" + "-"*60)
        print("SAMPLE DATA (First 5 rows)")
        print("-"*60)
        print(self.df.head())

    def get_basic_stats(self):
        """Get basic statistical summary"""
        if self.df is None:
            print("No data loaded. Call load_data() first.")
            return None

        print("\n" + "="*60)
        print("NUMERICAL COLUMNS STATISTICS")
        print("="*60)
        return self.df.describe()

    def get_categorical_summary(self, top_n: int = 10):
        """Get summary of categorical columns"""
        if self.df is None:
            print("No data loaded. Call load_data() first.")
            return

        categorical_cols = self.df.select_dtypes(include=['object']).columns

        print("\n" + "="*60)
        print("CATEGORICAL COLUMNS SUMMARY")
        print("="*60)

        for col in categorical_cols:
            print(f"\n{col}:")
            print(f"  Unique values: {self.df[col].nunique():,}")
            print(f"  Top {top_n} values:")
            value_counts = self.df[col].value_counts().head(top_n)
            for value, count in value_counts.items():
                # Truncate long values
                value_str = str(value)[:50] + "..." if len(str(value)) > 50 else str(value)
                pct = (count / len(self.df) * 100)
                print(f"    {value_str}: {count:,} ({pct:.1f}%)")


def quick_load(sample: bool = True, sample_size: int = 50000):
    """
    Quick function to load data with sensible defaults

    Args:
        sample: Whether to sample the data (recommended for exploration)
        sample_size: Size of sample

    Returns:
        pandas DataFrame
    """
    loader = JobDataLoader()
    df = loader.load_data(sample=sample, sample_size=sample_size)
    return df


if __name__ == "__main__":
    # Test the loader
    loader = JobDataLoader()
    df = loader.load_data(nrows=1000)  # Load first 1000 rows for testing
    loader.get_data_info()
    print(loader.get_basic_stats())
    loader.get_categorical_summary(top_n=5)
