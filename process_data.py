"""
Data Processing Script
Run this to process the full dataset and save cleaned data
"""

import sys
from pathlib import Path

# Add src to path
sys.path.append('src')

from data_loader import JobDataLoader
from data_processor import JobDataProcessor
from feature_engineer import JobFeatureEngineer

def main():
    print("\n" + "="*70)
    print(" "*20 + "SINGAPORE CAREER PULSE")
    print(" "*18 + "Data Processing Pipeline")
    print("="*70 + "\n")

    # Step 1: Load Data
    print("STEP 1: Loading Data")
    print("-"*70)
    loader = JobDataLoader()

    # Choose: sample or full dataset
    USE_SAMPLE = input("Use sample data for faster processing? (y/n): ").lower() == 'y'

    if USE_SAMPLE:
        SAMPLE_SIZE = 100000
        print(f"Loading sample of {SAMPLE_SIZE:,} rows...")
        df_raw = loader.load_data(sample=True, sample_size=SAMPLE_SIZE)
    else:
        print("Loading FULL dataset (this will take several minutes)...")
        df_raw = loader.load_data()

    print(f"✓ Loaded {len(df_raw):,} records\n")

    # Step 2: Process Data
    print("STEP 2: Processing Data")
    print("-"*70)
    processor = JobDataProcessor(df_raw)
    df_clean = processor.process_all(remove_outliers=True)
    print()

    # Step 3: Engineer Features
    print("STEP 3: Engineering Features")
    print("-"*70)
    engineer = JobFeatureEngineer(df_clean)
    df_final = engineer.create_all_features()
    print()

    # Step 4: Save Data
    print("STEP 4: Saving Processed Data")
    print("-"*70)
    output_path = Path('data/cleaned_job_data.csv')
    df_final.to_csv(output_path, index=False)
    print(f"✓ Saved to: {output_path}")
    print(f"  Shape: {df_final.shape[0]:,} rows × {df_final.shape[1]} columns")
    print(f"  File size: {output_path.stat().st_size / 1024**2:.2f} MB")

    # Summary statistics
    print("\n" + "="*70)
    print("PROCESSING COMPLETE - SUMMARY")
    print("="*70)
    print(f"Original records: {len(df_raw):,}")
    print(f"Final records: {len(df_final):,}")
    print(f"Retention rate: {len(df_final)/len(df_raw)*100:.1f}%")
    print(f"Total columns: {df_final.shape[1]}")
    print("="*70 + "\n")

    print("✓ Data is ready for analysis and dashboard creation!")
    print("  Next step: Run the Streamlit dashboard with: streamlit run streamlit_app/app.py\n")


if __name__ == "__main__":
    main()
