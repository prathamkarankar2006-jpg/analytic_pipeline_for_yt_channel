
from pathlib import Path
import sqlite3
import pandas as pd

# Find the database
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "youtube_analytics.db"

connection = sqlite3.connect(DB_PATH)

# Query 1: Top 10 videos by views
top_videos = pd.read_sql_query("""
    SELECT
        video_title,
        views,
        watch_time_hours,
        subscribers_gained
    FROM video_performance
    ORDER BY views DESC
    LIMIT 10;
""", connection)

print("\n--- TOP 10 VIDEOS BY VIEWS ---")
print(top_videos.to_string(index=False))


# Query 2: Top 10 videos by subscribers gained
top_subscribers = pd.read_sql_query("""
    SELECT
        video_title,
        views,
        subscribers_gained,
        subscriber_conversion_percent
    FROM video_performance
    ORDER BY subscribers_gained DESC
    LIMIT 10;
""", connection)

print("\n--- TOP 10 VIDEOS BY SUBSCRIBERS GAINED ---")
print(top_subscribers.to_string(index=False))


# Query 3: Monthly subscriber growth
monthly_growth = pd.read_sql_query("""
    SELECT
        strftime('%Y-%m', date) AS month,
        SUM(subscribers_gained) AS total_subscribers_gained
    FROM daily_channel_subscribers
    GROUP BY month
    ORDER BY month;
""", connection)

print("\n--- MONTHLY SUBSCRIBER GROWTH ---")
print(monthly_growth.to_string(index=False))

connection.close()
