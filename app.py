
# app.py
import streamlit as st
import pandas as pd

from utils.db_connection import get_connection, initialize_db
from pages.home import render as home_page
from pages.live_matches import render as live_matches_page
from pages.top_stats import render as top_stats_page
from pages.sql_queries import render as sql_queries_page
from pages.crud_operations import render as crud_page

st.set_page_config(page_title="🏏 Cricket Dashboard", layout="wide")

# One-time DB init per session
if "db_ready" not in st.session_state:
    try:
        initialize_db(reset=False)   # change to True to wipe & reseed
        st.session_state["db_ready"] = True
    except Exception as e:
        st.error(f"❌ Database setup failed: {e}")
        st.stop()

# Sidebar
st.sidebar.title("Navigation")
pages = [
    "Home Page",
    "Live Match Page",
    "Top Player Stats Page",
    "SQL Queries & Analytics Page",
    "CRUD Operations Page",
]
choice = st.sidebar.selectbox("Select Page", pages)

# Route
if choice == "Home Page":
    home_page()
elif choice == "Live Match Page":
    live_matches_page(get_connection)
elif choice == "Top Player Stats Page":
    top_stats_page(get_connection)
elif choice == "SQL Queries & Analytics Page":
    sql_queries_page(get_connection)
elif choice == "CRUD Operations Page":
    crud_page(get_connection)
