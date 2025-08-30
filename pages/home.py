
# pages/home.py
import streamlit as st

def render():
    st.title("🏏 Cricket Dashboard - Home")
    st.markdown(
        """
        This project demonstrates a Cricket Dashboard built with:
        - **Streamlit** for UI
        - **MySQL** for storage
        - Pages for **Live Matches**, **Top Player Stats**, **SQL Analytics**, and **CRUD**
        
        Use the sidebar to navigate.
        """
    )
