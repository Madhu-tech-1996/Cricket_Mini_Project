
# pages/sql_queries.py
import pandas as pd
import streamlit as st

QUERIES = {
    "Q1: Players representing India": "SELECT player_name, team, batting_style, bowling_style FROM Players WHERE team='IND'",
    "Q2: All matches (demo last 30d)": "SELECT match_desc, team1, team2, venue, status FROM Matches",
    "Q3: Top 10 run scorers": "SELECT player_name, SUM(runs) AS total_runs FROM Players GROUP BY player_name ORDER BY total_runs DESC LIMIT 10",
    "Q4: Matches by format": "SELECT match_format, COUNT(*) AS total_matches FROM Matches GROUP BY match_format",
    "Q5: Players per team": "SELECT team, COUNT(*) AS total_players FROM Players GROUP BY team",
    "Q6: Batsmen vs Bowlers": "SELECT CASE WHEN runs>0 THEN 'BAT' ELSE 'BOWL' END AS role, COUNT(*) AS total FROM Players GROUP BY role",
    "Q7: Players scoring >50 runs (any innings)": "SELECT player_name, runs FROM Players WHERE runs>50",
    "Q8: Players with wickets >0": "SELECT player_name, wickets FROM Players WHERE wickets>0",
    "Q9: Series with most matches": "SELECT series_name, num_matches FROM Series ORDER BY num_matches DESC LIMIT 1",
    "Q10: Matches per series": "SELECT series_id, COUNT(*) AS total_matches FROM Matches GROUP BY series_id",
    "Q11: Top 5 highest scores": "SELECT player_name, MAX(runs) AS highest_score FROM Players GROUP BY player_name ORDER BY highest_score DESC LIMIT 5",
    "Q12: Total runs per team": "SELECT team, SUM(runs) AS total_runs FROM Players GROUP BY team",
    "Q13: Average runs per match": "SELECT match_id, AVG(runs) AS avg_runs FROM Players GROUP BY match_id",
    "Q14: Players per match": "SELECT match_id, COUNT(*) AS total_players FROM Players GROUP BY match_id",
    "Q15: T20 matches": "SELECT * FROM Matches WHERE match_format='T20'",
    "Q16: ODI matches": "SELECT * FROM Matches WHERE match_format='ODI'",
    "Q17: Innings = 1": "SELECT player_name, runs FROM Players WHERE innings=1",
    "Q18: Innings = 2": "SELECT player_name, runs FROM Players WHERE innings=2",
    "Q19: Players without runs (NULL)": "SELECT player_name FROM Players WHERE runs IS NULL",
    "Q20: Players without wickets (NULL)": "SELECT player_name FROM Players WHERE wickets IS NULL",
    "Q21: Total matches": "SELECT COUNT(*) AS total_matches FROM Matches",
    "Q22: Total series": "SELECT COUNT(*) AS total_series FROM Series",
    "Q23: Total players": "SELECT COUNT(*) AS total_players FROM Players",
    "Q24: Players with both runs & wickets": "SELECT player_name, runs, wickets FROM Players WHERE runs IS NOT NULL AND wickets IS NOT NULL",
    "Q25: Series names & venues": "SELECT series_name, venues FROM Series",
}

def render(get_connection):
    st.title("📊 SQL Queries & Analytics")

    name = st.selectbox("Select Query", list(QUERIES.keys()))
    sql = QUERIES[name]

    tab1, tab2 = st.tabs(["View Query", "Execute"])
    with tab1:
        st.code(sql, language="sql")
    with tab2:
        if st.button("Run Selected Query"):
            conn = get_connection()
            cur = conn.cursor(dictionary=True)
            cur.execute(sql)
            res = cur.fetchall()
            if res:
                st.dataframe(pd.DataFrame(res), use_container_width=True)
            else:
                st.warning("No results.")
            cur.close()
            conn.close()
