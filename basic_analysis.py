import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Force interactive backend for plot display
plt.ion()  # Turn on interactive mode

class BasicAnalyzer:
    def __init__(self, df):
        self.df = df
    
    def partnership_trends(self):
        """Analyze trends over time using appropriate value proxy"""
        print("Columns in partnership_trends:", self.df.columns.tolist())
        try:
            if 'TimePeriod' in self.df.columns and 'Value' in self.df.columns:
                # UN SDG data
                print(f"Value column has {self.df['Value'].isnull().sum()} missing values")
                yearly_data = self.df.dropna(subset=['Value']).groupby('TimePeriod')['Value'].sum()
                print(f"Yearly data length after grouping: {len(yearly_data)}")
                if not yearly_data.empty:
                    plt.figure(figsize=(10, 6))
                    yearly_data.plot(kind='line')
                    plt.title('Trends Over Time (Proxy: Value)')
                    plt.xlabel('Year')
                    plt.ylabel('Total Value')
                    plt.show(block=False)  # Non-blocking show
                    plt.pause(2)  # Pause to keep window open
                    return yearly_data
            elif 'year' in self.df.columns and 'indicator_value' in self.df.columns:
                # World Bank data
                print(f"Indicator_value column has {self.df['indicator_value'].isnull().sum()} missing values")
                yearly_data = self.df.dropna(subset=['indicator_value']).groupby('year')['indicator_value'].sum()
                print(f"Yearly data length after grouping: {len(yearly_data)}")
                if not yearly_data.empty:
                    plt.figure(figsize=(10, 6))
                    yearly_data.plot(kind='line')
                    plt.title('GDP Trends Over Time')
                    plt.xlabel('Year')
                    plt.ylabel('Total GDP (USD)')
                    plt.show(block=False)
                    plt.pause(2)
                    return yearly_data
            else:
                print("No suitable time or value columns found for trend analysis")
                return None
        except Exception as e:
            print(f"Error in partnership_trends: {e}")
            return None
    
    def country_analysis(self):
        """Analyze data by country using appropriate value proxy"""
        print("Columns in country_analysis:", self.df.columns.tolist())
        try:
            if 'GeoAreaName' in self.df.columns and 'Value' in self.df.columns:
                # UN SDG data
                print(f"Value column has {self.df['Value'].isnull().sum()} missing values")
                country_counts = self.df.dropna(subset=['Value']).groupby('GeoAreaName')['Value'].sum().nlargest(10)
                print(f"Country counts length after grouping: {len(country_counts)}")
                if not country_counts.empty:
                    plt.figure(figsize=(12, 6))
                    country_counts.plot(kind='bar')
                    plt.title('Top 10 Countries by Total Value')
                    plt.xlabel('Country')
                    plt.ylabel('Total Value')
                    plt.xticks(rotation=45)
                    plt.show(block=False)
                    plt.pause(2)
                    return country_counts
            elif 'country_name' in self.df.columns and 'indicator_value' in self.df.columns:
                # World Bank data
                print(f"Indicator_value column has {self.df['indicator_value'].isnull().sum()} missing values")
                country_counts = self.df.dropna(subset=['indicator_value']).groupby('country_name')['indicator_value'].sum().nlargest(10)
                print(f"Country counts length after grouping: {len(country_counts)}")
                if not country_counts.empty:
                    plt.figure(figsize=(12, 6))
                    country_counts.plot(kind='bar')
                    plt.title('Top 10 Countries by Total GDP')
                    plt.xlabel('Country')
                    plt.ylabel('Total GDP (USD)')
                    plt.xticks(rotation=45)
                    plt.show(block=False)
                    plt.pause(2)
                    return country_counts
            else:
                print("No suitable country or value columns found")
                return None
        except Exception as e:
            print(f"Error in country_analysis: {e}")
            return None
    
    def correlation_analysis(self):
        """Find correlations between numeric variables"""
        print("Columns in correlation_analysis:", self.df.columns.tolist())
        numeric_df = self.df.select_dtypes(include=[np.number])
        print(f"Numeric columns: {numeric_df.columns.tolist()}")
        if not numeric_df.empty:
            try:
                correlation_matrix = numeric_df.corr()
                if not correlation_matrix.empty:
                    plt.figure(figsize=(10, 8))
                    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0)
                    plt.title('Correlation Matrix')
                    plt.show(block=False)
                    plt.pause(2)
                    return correlation_matrix
                else:
                    print("Correlation matrix is empty due to insufficient variance")
            except Exception as e:
                print(f"Error in correlation calculation: {e}")
        else:
            print("No numeric columns found for correlation analysis")
            return None

# Example usage
if __name__ == "__main__":
    # Load cleaned UN SDG data with debug
    df_sdg = pd.read_csv('data\\raw\\un_sdg17_data.csv', encoding='utf-8')
    print("UN SDG Data columns at load:", df_sdg.columns.tolist())
    analyzer_sdg = BasicAnalyzer(df_sdg)
    analyzer_sdg.partnership_trends()
    analyzer_sdg.country_analysis()
    analyzer_sdg.correlation_analysis()

    # Load cleaned World Bank data
    df_wb = pd.read_csv('world_bank_gdp_data.csv')
    print("World Bank Data columns at load:", df_wb.columns.tolist())
    analyzer_wb = BasicAnalyzer(df_wb)
    analyzer_wb.partnership_trends()
    analyzer_wb.country_analysis()
    analyzer_wb.correlation_analysis()