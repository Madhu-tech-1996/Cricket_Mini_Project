
# pages/top_stats.py
import pandas as pd
import streamlit as st

def render(get_connection):
    st.title("📈 Top Player Stats")

    conn = get_connection()
    cur = conn.cursor(dictionary=True)

    # Top run scorers
    cur.execute("""
        SELECT player_name, SUM(runs) AS total_runs
        FROM Players
        GROUP BY player_name
        ORDER BY total_runs DESC
        LIMIT 10
    """)
    top_runs = cur.fetchall()
    df_runs = pd.DataFrame(top_runs)
    st.subheader("Top 10 by Runs")
    if not df_runs.empty:
        st.dataframe(df_runs, use_container_width=True)
    else:
        st.info("No data.")

    # Top wicket takers
    cur.execute("""
        SELECT player_name, SUM(wickets) AS total_wickets
        FROM Players
        GROUP BY player_name
        ORDER BY total_wickets DESC
        LIMIT 10
    """)
    top_wkts = cur.fetchall()
    df_wkts = pd.DataFrame(top_wkts)
    st.subheader("Top 10 by Wickets")
    if not df_wkts.empty:
        st.dataframe(df_wkts, use_container_width=True)

    # Player picker -> all appearances
    st.subheader("Player Details")
    if df_runs.empty:
        names = []
    else:
        names = df_runs["player_name"].tolist()
    selected = st.selectbox("Pick a player", names) if names else None
    if selected:
        cur.execute("SELECT * FROM Players WHERE player_name=%s", (selected,))
        st.dataframe(pd.DataFrame(cur.fetchall()), use_container_width=True)

    cur.close()
    conn.close()
