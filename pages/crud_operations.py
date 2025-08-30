
# pages/crud_operations.py
import pandas as pd
import streamlit as st

def render(get_connection):
    st.title("✏️ CRUD Operations")

    # ADD
    st.subheader("Add New Player")
    with st.form("add_player"):
        col1, col2, col3 = st.columns(3)
        match_id = col1.number_input("Match ID", min_value=1, step=1)
        series_id = col2.number_input("Series ID", min_value=1, step=1)
        team = col3.text_input("Team (e.g., IND)")
        player_name = st.text_input("Player Name")
        c1, c2, c3 = st.columns(3)
        batting_style = c1.text_input("Batting Style")
        bowling_style = c2.text_input("Bowling Style")
        innings = c3.number_input("Innings", min_value=1, step=1, value=1)
        c4, c5 = st.columns(2)
        runs = c4.number_input("Runs", min_value=0, step=1, value=0)
        wickets = c5.number_input("Wickets", min_value=0, step=1, value=0)
        add_submit = st.form_submit_button("Add Player")
    if add_submit:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO Players (match_id, series_id, team, player_name, batting_style, bowling_style, innings, runs, wickets)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, (match_id, series_id, team, player_name, batting_style, bowling_style, innings, runs, wickets))
        conn.commit()
        cur.close()
        conn.close()
        st.success(f"✅ Added {player_name}")

    # UPDATE
    st.subheader("Update Player (by player_id)")
    with st.form("update_player"):
        pid = st.number_input("player_id", min_value=1, step=1)
        new_runs = st.number_input("New Runs", min_value=0, step=1)
        new_wkts = st.number_input("New Wickets", min_value=0, step=1)
        upd_submit = st.form_submit_button("Update")
    if upd_submit:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("UPDATE Players SET runs=%s, wickets=%s WHERE player_id=%s", (new_runs, new_wkts, pid))
        conn.commit()
        cur.close()
        conn.close()
        st.success(f"✅ Updated player_id {pid}")

    # DELETE
    st.subheader("Delete Player (by player_id)")
    with st.form("delete_player"):
        del_pid = st.number_input("player_id to delete", min_value=1, step=1, key="del_pid")
        del_submit = st.form_submit_button("Delete")
    if del_submit:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM Players WHERE player_id=%s", (del_pid,))
        conn.commit()
        cur.close()
        conn.close()
        st.success(f"🗑️ Deleted player_id {del_pid}")

    # VIEW
    st.subheader("All Players")
    if st.button("Refresh Players Table"):
        conn = get_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM Players ORDER BY player_id DESC")
        st.dataframe(pd.DataFrame(cur.fetchall()), use_container_width=True)
        cur.close()
        conn.close()
