
# pages/live_matches.py
import pandas as pd
import streamlit as st

def render(get_connection):
    st.title("🏏 Live Match Page")

    conn = get_connection()
    cur = conn.cursor(dictionary=True)

    # Fetch only 10 matches
    cur.execute("""
        SELECT match_id, team1, team2, match_desc, match_format, venue, status
        FROM Matches
        ORDER BY match_id DESC
        LIMIT 10
    """)
    rows = cur.fetchall()
    if not rows:
        st.warning("No matches available.")
        cur.close()
        conn.close()
        return

    # Build selector
    label_to_id = {f"{r['team1']} vs {r['team2']} ({r['match_desc']})": r["match_id"] for r in rows}
    sel_label = st.selectbox("Select Team vs Team (Match)", list(label_to_id.keys()))
    match_id = label_to_id[sel_label]

    # Match details
    match = next(r for r in rows if r["match_id"] == match_id)
    st.subheader(f"{match['match_desc']} • {match['match_format']}")
    col1, col2, col3 = st.columns(3)
    col1.metric("Teams", f"{match['team1']} vs {match['team2']}")
    col2.metric("Venue", match["venue"])
    col3.metric("Status", match["status"])

    # Player table
    cur.execute("""
        SELECT team, player_name, batting_style, bowling_style, innings, runs, wickets
        FROM Players
        WHERE match_id = %s
        ORDER BY team, player_name
    """, (match_id,))
    players = cur.fetchall()

    if players:
        df = pd.DataFrame(players)
        st.subheader("Players & Innings (Both Teams)")
        st.dataframe(df, use_container_width=True)

        # Split by team
        t1, t2 = match["team1"], match["team2"]
        st.markdown("### Team-wise")
        c1, c2 = st.columns(2)
        c1.markdown(f"**{t1}**")
        c1.dataframe(df[df["team"] == t1], use_container_width=True)
        c2.markdown(f"**{t2}**")
        c2.dataframe(df[df["team"] == t2], use_container_width=True)
    else:
        st.info("No player data for this match.")

    cur.close()
    conn.close()
