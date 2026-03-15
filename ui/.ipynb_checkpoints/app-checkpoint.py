import sys
import os
import streamlit as st

# fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from model.recommendation import get_item_details, recommend_items


# function to convert rating into stars
def display_stars(rating):
    full_stars = int(rating)
    half_star = 1 if rating - full_stars >= 0.5 else 0
    empty_stars = 5 - full_stars - half_star

    return "⭐" * full_stars + "✨" * half_star + "☆" * empty_stars


st.title("☕ Smart Cafe Menu")

st.write("Enter an item name to see price, predicted rating and recommendations")

item_name = st.text_input("Enter Item Name")


if st.button("Search"):

    result = get_item_details(item_name)

    if result:

        st.success("Item Found")

        st.subheader("Item Details")

        st.write("Item :", result['item'])
        st.write("Price : ₹", result['price'])

        stars = display_stars(result['rating'])
        st.write("Predicted Rating :", stars, f"({result['rating']})")

        st.write("Category :", result['category'])

        st.subheader("Recommended Items")

        rec = recommend_items(result['category'])

        for r in rec:
            if r != result['item']:
                st.write("👉", r)

    else:

        st.error("Item not found in menu")