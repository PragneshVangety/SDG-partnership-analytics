import pandas as pd

# Load your real UN data
try:
    df = pd.read_csv('data\\raw\\un_sdg17_data.csv')  # Adjust path if needed
    
    print("🎉 SUCCESS! UN SDG Data loaded!")
    print(f"Dataset shape: {df.shape} (rows x columns)")
    print(f"\nColumns: {list(df.columns[:10])}...")  # Show first 10 columns
    print(f"\nCountries: {df.iloc[:, 0].unique()[:10] if len(df) > 0 else 'No data'}")
    print(f"\nFirst few rows:")
    print(df.head())
    
except Exception as e:
    print(f"Error loading data: {e}")
    print("Make sure the file path is correct!")