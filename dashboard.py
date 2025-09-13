import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
import os
# Page configuration
st.set_page_config(
    page_title="SDG Partnership Analytics",
    page_icon="🌍",
    layout="wide"
)

class PartnershipDashboard:
    def __init__(self):
        self.load_real_data()
    
    def load_real_data(self):
        """Load real UN SDG and World Bank data"""
        # Load UN SDG data
        self.df_sdg = pd.read_csv('data/raw/un_sdg17_data.csv', encoding='utf-8')
        # Clean and prepare UN SDG data (e.g., remove rows with missing Value)
        self.df_sdg = self.df_sdg.dropna(subset=['Value']).copy()
        self.df_sdg['year'] = self.df_sdg['TimePeriod']  # Map TimePeriod to year for consistency
        self.df_sdg = self.df_sdg.rename(columns={'GeoAreaName': 'country', 'Value': 'partnerships'})

        # Load World Bank data
        self.df_wb = pd.read_csv('world_bank_gdp_data.csv')
        # Clean and prepare World Bank data
        self.df_wb = self.df_wb.dropna(subset=['indicator_value']).copy()
        self.df_wb = self.df_wb.rename(columns={'country_name': 'country', 'indicator_value': 'partnerships'})

        # Initially use UN SDG data
        self.df = self.df_sdg
    
    def render_sidebar(self):
        """Create sidebar filters and dataset selector"""
        st.sidebar.header("🔧 Filters")
        
        # Dataset selector
        dataset = st.sidebar.radio(
            "Select Dataset",
            ("UN SDG Data", "World Bank Data"),
            index=0  # Default to UN SDG
        )
        if dataset == "World Bank Data":
            self.df = self.df_wb
        else:
            self.df = self.df_sdg
        
        # Year filter
        years = sorted(self.df['year'].unique())
        selected_years = st.sidebar.multiselect(
            "Select Years",
            years,
            default=years[-3:] if years else []  # Last 3 years by default
        )
        
        # Country filter
        countries = sorted(self.df['country'].unique())
        selected_countries = st.sidebar.multiselect(
            "Select Countries",
            countries,
            default=countries[:5] if countries else []  # First 5 countries by default
        )
        
        return selected_years, selected_countries
    
    def filter_data(self, years, countries):
        """Filter data based on selections"""
        filtered_df = self.df
        if years and countries:
            filtered_df = filtered_df[
                (filtered_df['year'].isin(years)) & 
                (filtered_df['country'].isin(countries))
            ]
        return filtered_df
    
    def render_metrics(self, filtered_df):
        """Display key metrics"""
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            total_partnerships = filtered_df['partnerships'].sum()
            st.metric("Total Partnerships", f"{total_partnerships:,}")
        
        with col2:
            total_funding = filtered_df['partnerships'].sum()  # Use partnerships as proxy for funding
            st.metric("Total Funding (Proxy)", f"${total_funding:.1f}M")
        
        with col3:
            avg_value = filtered_df['partnerships'].mean() if not filtered_df.empty else 0
            st.metric("Avg Partnership Value", f"{avg_value:.2f}")
        
        with col4:
            count_countries = filtered_df['country'].nunique()
            st.metric("Unique Countries", f"{count_countries}")
    
    def render_charts(self, filtered_df):
        """Create visualizations"""
        # Partnership trends
        st.subheader("📈 Partnership Trends Over Time")
        yearly_trends = filtered_df.groupby('year')['partnerships'].sum().reset_index()
        fig1 = px.line(yearly_trends, x='year', y='partnerships', 
                      title="Total Partnerships by Year")
        st.plotly_chart(fig1, use_container_width=True)
        
        # Country comparison
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🌍 Partnerships by Country")
            country_data = filtered_df.groupby('country')['partnerships'].sum().reset_index()
            fig2 = px.bar(country_data, x='country', y='partnerships',
                         title="Total Partnerships by Country")
            fig2.update_xaxes(tickangle=45)
            st.plotly_chart(fig2, use_container_width=True)
        
        with col2:
            st.subheader("💰 Funding Distribution")
            funding_data = filtered_df.groupby('country')['partnerships'].sum().reset_index()
            fig3 = px.pie(funding_data, values='partnerships', names='country',
                         title="Funding Distribution by Country (Proxy)")
            st.plotly_chart(fig3, use_container_width=True)
        
        # Scatter plot (using TimePeriod or year as a proxy for analysis)
        st.subheader("🎯 Partnerships vs Year")
        fig4 = px.scatter(filtered_df, x='year', y='partnerships',
                         size='partnerships', color='country',
                         title="Partnerships Over Time by Country")
        st.plotly_chart(fig4, use_container_width=True)
    
    def render_data_table(self, filtered_df):
        """Display data table"""
        st.subheader("📊 Raw Data")
        st.dataframe(filtered_df.round(2), use_container_width=True)
    
    def run(self):
        """Main dashboard function"""
        # Header
        st.title("🌍 SDG Partnership Analytics Dashboard")
        st.markdown("**Analyzing Global Partnerships for Sustainable Development Goals**")
        
        # Sidebar
        selected_years, selected_countries = self.render_sidebar()
        
        # Filter data
        filtered_df = self.filter_data(selected_years, selected_countries)
        
        if filtered_df.empty:
            st.warning("No data available for selected filters. Please adjust your selection.")
            return
        
        # Main content
        self.render_metrics(filtered_df)
        st.markdown("---")
        self.render_charts(filtered_df)
        st.markdown("---")
        self.render_data_table(filtered_df)

# Run the dashboard
if __name__ == "__main__":
    dashboard = PartnershipDashboard()
    dashboard.run()