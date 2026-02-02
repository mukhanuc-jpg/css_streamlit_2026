#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jan 30 22:32:49 2026

@author: cynthiamukhanu
"""

import streamlit as st
import pandas as pd
import numpy as np

# Set page title
st.set_page_config(page_title="Valentine Wine Dashboard", layout="wide")

# Sidebar Menu
st.sidebar.title("Navigation")
menu = st.sidebar.radio(
    "Go to:",
    ["Wine Overview", "Most Popular Wines", "Filters & Charts", "Contact"]
)

# Dummy wine sales data
wine_data = pd.DataFrame({
    "Wine Name": ["Red Velvet", "Rosé Romance", "Champagne Dreams", "Merlot Magic", "Pinot Noir Passion"],
    "Type": ["Red", "Rosé", "Sparkling", "Red", "Red"],
    "Price (USD)": [25, 30, 45, 20, 35],
    "Region": ["France", "Italy", "France", "Chile", "USA"],
    "Units Sold": [150, 200, 180, 120, 220]
})

# Sections based on menu selection
if menu == "Wine Overview":
    st.title("Valentine Wine Overview")
    st.write("""
        Welcome to the Valentine Wine Dashboard! 
        Here you can explore the most popular wines sold during Valentine's Day.
    """)
    st.dataframe(wine_data)

elif menu == "Most Popular Wines":
    st.title("Top Selling Wines")
    top_wines = wine_data.sort_values(by="Units Sold", ascending=False)
    st.bar_chart(top_wines.set_index("Wine Name")["Units Sold"])
    st.write("### Detailed Table")
    st.dataframe(top_wines)

elif menu == "Filters & Charts":
    st.title("Filter and Explore Wine Sales")
    # Filter by wine type
    wine_type = st.selectbox("Select Wine Type", options=["All"] + wine_data["Type"].unique().tolist())
    filtered_data = wine_data if wine_type == "All" else wine_data[wine_data["Type"] == wine_type]
    
    # Filter by price
    price_range = st.slider("Select Price Range (USD)", 
                            float(wine_data["Price (USD)"].min()), 
                            float(wine_data["Price (USD)"].max()), 
                            (float(wine_data["Price (USD)"].min()), float(wine_data["Price (USD)"].max())))
    filtered_data = filtered_data[
        filtered_data["Price (USD)"].between(price_range[0], price_range[1])
    ]
    
    st.write("### Filtered Wine Data")
    st.dataframe(filtered_data)
    
    # Chart for filtered results
    st.write("### Units Sold Chart")
    st.bar_chart(filtered_data.set_index("Wine Name")["Units Sold"])

elif menu == "Contact":
    st.header("Contact Information")
    st.write("For inquiries, please contact: valentine.wines@example.com")
