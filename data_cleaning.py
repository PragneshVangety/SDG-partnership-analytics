import pandas as pd
import numpy as np

class DataCleaner:
    def __init__(self):
        pass
    
    def clean_dataset(self, df):
        """Basic data cleaning steps"""
        print(f"Original dataset shape: {df.shape}")
        
        # Remove completely empty rows
        df = df.dropna(how='all')
        print(f"After removing empty rows: {df.shape}")
        
        # Handle missing values in numeric columns by filling with median
        numeric_columns = df.select_dtypes(include=[np.number]).columns
        df[numeric_columns] = df[numeric_columns].fillna(df[numeric_columns].median())
        
        # Clean text columns by stripping whitespace
        text_columns = df.select_dtypes(include=['object']).columns
        for col in text_columns:
            df[col] = df[col].astype(str).str.strip()
        
        print(f"Final dataset shape: {df.shape}")
        return df
    
    def get_data_summary(self, df):
        """Get basic statistics about the dataset"""
        summary = {
            'total_rows': len(df),
            'total_columns': len(df.columns),
            'missing_values': df.isnull().sum().sum(),
            'numeric_columns': len(df.select_dtypes(include=[np.number]).columns),
            'text_columns': len(df.select_dtypes(include=['object']).columns)
        }
        return summary

# Example usage (uncomment and adjust file path to test)
if __name__ == "__main__":
    # Test with UN SDG data
    df_sdg = pd.read_csv('data\\raw\\un_sdg17_data.csv')  # Adjust path if needed
    cleaner = DataCleaner()
    clean_sdg_df = cleaner.clean_dataset(df_sdg)
    summary_sdg = cleaner.get_data_summary(clean_sdg_df)
    print("UN SDG Data cleaning summary:", summary_sdg)

    # Test with World Bank data
    df_wb = pd.read_csv('world_bank_gdp_data.csv')  # Ensure this file exists
    clean_wb_df = cleaner.clean_dataset(df_wb)
    summary_wb = cleaner.get_data_summary(clean_wb_df)
    print("World Bank Data cleaning summary:", summary_wb)