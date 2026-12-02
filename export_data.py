
from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "database" / "youtube_analytics.db"
EXPORT_DIR = BASE_DIR / "dashboard" / "data"

EXPORT_DIR.mkdir(parents=True, exist_ok=True)

connection = sqlite3.connect(DB_PATH)

try:
    # Export top videos by views
    top_videos = pd.read_sql_query("""
        SELECT video_title, views, watch_time_hours,
               subscribers_gained, engagement_rate_percent
        FROM video_performance
        ORDER BY views DESC
    """, connection)

    top_videos.to_csv(
        EXPORT_DIR / "video_performance.csv",
        index=False
    )

    # Export monthly subscriber growth
    monthly_growth = pd.read_sql_query("""
        SELECT
            strftime('%Y-%m', date) AS month,
            SUM(subscribers_gained) AS subscribers_gained
        FROM daily_channel_subscribers
        GROUP BY month
        ORDER BY month
    """, connection)

    monthly_growth.to_csv(
        EXPORT_DIR / "monthly_growth.csv",
        index=False
    )

    print("Power BI data exports completed!")

finally:
    connection.close()
