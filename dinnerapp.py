import streamlit as st
import random

st.title("🍽️ What does 우리 애기 wanna have for dinner tonight?")

dinner_options = [
    "Tacos 🌮",
    "Chicken porridge 🍲",
    "Pasta 🍝",
    "Katsudon 🍚",
    "Kimchi jjigae 🥘"
]

choice = st.selectbox(
    "Choose your dinner ❤️",
    dinner_options
)

if st.button("This one! 😋"):
    st.success(f"Tonight we're having {choice}!")

if st.button("I can't decide 🎲"):
    result = random.choice(dinner_options)
    st.success(f"Okay then... we're having {result}!")