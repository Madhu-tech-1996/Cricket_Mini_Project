
# utils/db_connection.py
import mysql.connector
from mysql.connector import Error

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Madhu@96",
    "database": "cricket",
}

def _ensure_database():
    """Create the database if it doesn't exist."""
    try:
        tmp = mysql.connector.connect(
            host=DB_CONFIG["host"],
            user=DB_CONFIG["user"],
            password=DB_CONFIG["password"],
        )
        cur = tmp.cursor()
        cur.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
        cur.close()
        tmp.close()
    except Error as e:
        raise RuntimeError(f"Failed to ensure database: {e}")

def get_connection():
    """Return a connection to the cricket DB (ensuring DB exists)."""
    _ensure_database()
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except Error as e:
        raise RuntimeError(f"DB connection failed: {e}")

def initialize_db(reset: bool = False):
    """
    Create tables if needed and seed sample data.
    If reset=True, drops and recreates tables before seeding.
    """
    conn = get_connection()
    cur = conn.cursor()

    if reset:
        cur.execute("SET FOREIGN_KEY_CHECKS = 0;")
        cur.execute("DROP TABLE IF EXISTS Players")
        cur.execute("DROP TABLE IF EXISTS Matches")
        cur.execute("DROP TABLE IF EXISTS Series")
        cur.execute("SET FOREIGN_KEY_CHECKS = 1;")

    # Create tables (idempotent)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS Series (
            series_id INT PRIMARY KEY,
            series_name VARCHAR(255),
            num_matches INT,
            teams TEXT,
            venues TEXT
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS Matches (
            match_id INT PRIMARY KEY,
            series_id INT,
            match_desc VARCHAR(255),
            match_format VARCHAR(50),
            team1 VARCHAR(100),
            team2 VARCHAR(100),
            venue VARCHAR(255),
            status VARCHAR(50),
            FOREIGN KEY (series_id) REFERENCES Series(series_id)
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS Players (
            player_id INT AUTO_INCREMENT PRIMARY KEY,
            match_id INT,
            series_id INT,
            team VARCHAR(100),
            player_name VARCHAR(255),
            batting_style VARCHAR(50),
            bowling_style VARCHAR(50),
            innings INT,
            runs INT,
            wickets INT,
            FOREIGN KEY (match_id) REFERENCES Matches(match_id),
            FOREIGN KEY (series_id) REFERENCES Series(series_id)
        )
    """)

    # Seed only if empty
    cur.execute("SELECT COUNT(*) FROM Series")
    need_seed = cur.fetchone()[0] == 0

    if need_seed:
        series_rows = [
            (101, "IND vs AUS T20I", 2, "IND,AUS", "Mumbai,Delhi"),
            (102, "ENG vs NZ ODI", 2, "ENG,NZ", "London,Auckland"),
        ]
        cur.executemany(
            "INSERT INTO Series (series_id, series_name, num_matches, teams, venues) VALUES (%s,%s,%s,%s,%s)",
            series_rows,
        )

        match_rows = [
            (201, 101, "IND vs AUS - 1st T20I", "T20", "IND", "AUS", "Mumbai", "Completed"),
            (202, 101, "IND vs AUS - 2nd T20I", "T20", "IND", "AUS", "Delhi", "Live"),
            (203, 102, "ENG vs NZ - 1st ODI", "ODI", "ENG", "NZ", "London", "Completed"),
            (204, 102, "ENG vs NZ - 2nd ODI", "ODI", "ENG", "NZ", "Auckland", "Scheduled"),
        ]
        cur.executemany(
            "INSERT INTO Matches (match_id, series_id, match_desc, match_format, team1, team2, venue, status) "
            "VALUES (%s,%s,%s,%s,%s,%s,%s,%s)",
            match_rows,
        )

        player_rows = [
            (201, 101, "IND", "Rohit Sharma", "Right-hand", "Right-arm", 1, 45, 0),
            (201, 101, "AUS", "David Warner", "Left-hand", "Right-arm", 1, 50, 0),
            (202, 101, "IND", "Virat Kohli", "Right-hand", "Right-arm", 1, 70, 0),
            (202, 101, "AUS", "Pat Cummins", "Right-hand", "Right-arm", 1, 20, 2),
            (203, 102, "ENG", "Joe Root", "Right-hand", "Right-arm", 1, 80, 1),
            (203, 102, "NZ", "Kane Williamson", "Right-hand", "Right-arm", 1, 75, 0),
        ]
        cur.executemany(
            "INSERT INTO Players (match_id, series_id, team, player_name, batting_style, bowling_style, innings, runs, wickets) "
            "VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)",
            player_rows,
        )

    conn.commit()
    cur.close()
    conn.close()
