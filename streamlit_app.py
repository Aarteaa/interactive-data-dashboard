import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# Set page configuration for a wide, clean look
st.set_page_config(layout="wide", page_title="Interactive Sales Analytics")

# --- Data Generation (Restored Code) ---
@st.cache_data 
def load_data():
    np.random.seed(42)
    df = pd.DataFrame({
        'Date': pd.date_date_range('2024-01-01', periods=100, freq='D'),
        'Revenue': np.random.randint(1000, 5000, 100),
        'Units': np.random.randint(10, 100, 100),
        'Product_Line': np.random.choice(['Electronics', 'Office Supplies', 'Apparel'], 100)
    })
    return df

df = load_data()

# --- Sidebar Filters ---
st.sidebar.header('Filter Controls')
product_selection = st.sidebar.multiselect(
    'Select Product Line:',
    options=df['Product_Line'].unique(),
    default=df['Product_Line'].unique()
)

# Apply filter
df_filtered = df[df['Product_Line'].isin(product_selection)]

# --- Main Dashboard Content ---
st.title("💰 Sales Performance Dashboard")
st.markdown("### Interactive Analysis by Product")

# Calculate Key Metric
total_sales = df_filtered['Revenue'].sum()
st.metric(label="Total Revenue Selected", value=f"${total_sales:,.2f}")

# Create Interactive Chart
sales_by_product = df_filtered.groupby('Product_Line')['Revenue'].sum().reset_index()
fig = px.bar(
    sales_by_product, 
    x='Product_Line', 
    y='Revenue',
    title='Revenue by Product Line',
    hover_data=['Product_Line', 'Revenue']
)
# Display the chart
st.plotly_chart(fig, use_container_width=True)

# Show Raw Data at the bottom
st.markdown("---")
st.subheader("Filtered Data Preview")
st.dataframe(df_filtered)

if __name__ == '__main__':
    pass # Streamlit handles app execution