import os
import duckdb

if os.path.exists("emotion_analysis.db"):
    os.remove("emotion_analysis.db")

con = duckdb.connect("emotion_analysis.db")

# Create tables
with open("schema.sql") as f:
    con.execute(f.read())

# Load CSVs
con.execute("""
INSERT INTO videos
SELECT *
FROM read_csv_auto('data/videos.csv');
""")

con.execute("""
INSERT INTO viewers
SELECT *
FROM read_csv_auto('data/viewers.csv');
""")

con.execute("""
INSERT INTO viewer_sessions
SELECT *
FROM read_csv_auto('data/viewer_sessions.csv');
""")

con.execute("""
INSERT INTO emotion_events
SELECT *
FROM read_csv_auto('data/emotion_events.csv');
""")

con.execute("""
INSERT INTO surveys
SELECT *
FROM read_csv_auto('data/surveys.csv');
""")

print("DuckDB database loaded successfully.")