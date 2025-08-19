
import streamlit as st

st.title("Fantasy Football Helper (Option 3 - v2)")
st.write("This is a simplified fantasy football assistant.")

player = st.text_input("Enter player name:")
if player:
    st.write(f"Showing projections for {player}... (demo data)")

