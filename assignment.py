import streamlit as st
import pandas as pd

# Set page
st.set_page_config(page_title="SA Kids Cartoon Selector", layout="wide")

# Sidebar navigation
st.sidebar.title("Navigation")
menu = st.sidebar.radio(
    "Go to:",
    ["Cartoon List", "Top Picks", "Filter Cartoons", "Contact"]
)

# SA-focused cartoon data
cartoon_data = pd.DataFrame({
    "Cartoon Name": [
        "Jabu's Jungle",
        "Jungle Beat",
        "Kiff",
        "Tom & Jerry",
        "Powerpuff Girls",
        "Ben 10",
        "SpongeBob SquarePants",
        "Spidey and His Amazing Friends",
        "Cocomelon",
        "Ms Rachel",
        "Baby Shark"
    ],
    "Origin": [
        "South Africa",
        "South Africa",
        "South Africa / International",
        "International",
        "International",
        "International",
        "International",
        "International",
        "International",
        "International",
        "International"
    ],
    "Age Group": [
        "4+",
        "4+",
        "6+",
        "6+",
        "6+",
        "8+",
        "6+",
        "4+",
        "2+",
        "2+",
        "2+"
    ],
    "Fun Rating": [
        4.7, 4.8, 4.5, 4.9, 4.6,
        4.5, 4.8, 4.7, 4.6, 4.9, 4.8
    ],
    "Votes": [
        180, 200, 150, 300, 240,
        220, 280, 210, 260, 290, 275
    ]
})

# Page content
if menu == "Cartoon List":
    st.title("Popular Cartoons in South Africa 🇿🇦")
    st.write("Explore cartoons that kids in South Africa love!")
    st.dataframe(cartoon_data)

elif menu == "Top Picks":
    st.title("Top Loved Cartoons ⭐")
    top = cartoon_data.sort_values(by="Votes", ascending=False)
    st.bar_chart(top.set_index("Cartoon Name")["Votes"])
    st.dataframe(top)

elif menu == "Filter Cartoons":
    st.title("Find Cartoons You Like 🎨")

    origin_filter = st.selectbox(
        "Show cartoons from:",
        ["All", "South Africa", "International"]
    )

    filtered = cartoon_data if origin_filter == "All" else cartoon_data[
        cartoon_data["Origin"].str.contains(origin_filter)
    ]

    age_level = st.selectbox(
        "Choose age group:",
        ["All", "2+", "4+", "6+", "8+"]
    )
    if age_level != "All":
        filtered = filtered[filtered["Age Group"] == age_level]

    min_rating = st.slider("Minimum Fun Rating ⭐", 0.0, 5.0, 3.0)
    filtered = filtered[filtered["Fun Rating"] >= min_rating]

    st.dataframe(filtered)
    st.bar_chart(filtered.set_index("Cartoon Name")["Votes"])

elif menu == "Contact":
    st.header("Contact 📧")
    st.write("Send us your favourite cartoon ideas!")
    st.write("📩 mukhanuc@gmail.com")
