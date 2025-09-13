import requests
import pandas as pd

def get_world_bank_data(indicator, countries=['USA', 'IND', 'CHN']):
    url = f"http://api.worldbank.org/v2/country/{';'.join(countries)}/indicator/{indicator}"
    params = {
        'format': 'json',
        'per_page': 1000,
        'date': '2010:2023'
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        data = response.json()
        if len(data) > 1:
            df = pd.DataFrame(data[1])
            # Extract values from nested dictionaries
            df['indicator_id'] = df['indicator'].apply(lambda x: x['id'] if isinstance(x, dict) else x)
            df['indicator_value'] = pd.to_numeric(df['value'], errors='coerce')
            df['country_code'] = df['country'].apply(lambda x: x['id'] if isinstance(x, dict) else x)
            df['country_name'] = df['country'].apply(lambda x: x['value'] if isinstance(x, dict) else x)
            df['year'] = pd.to_numeric(df['date'], errors='coerce')
            # Select and rename relevant columns
            df = df[['indicator_id', 'indicator_value', 'country_code', 'country_name', 'year']]
            return df
    return None

# Test with GDP data
gdp_data = get_world_bank_data('NY.GDP.MKTP.CD')
if gdp_data is not None:
    print("World Bank data retrieved successfully!")
    print(gdp_data.head())
    # Save to CSV
    gdp_data.to_csv('world_bank_gdp_data.csv', index=False)
    print("Data saved to 'world_bank_gdp_data.csv'")
else:
    print("Failed to retrieve data")