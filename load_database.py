
from pathlib import Path
import sqlite3
import pandas as pd

# 1. Define project folders
BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_DIR = BASE_DIR / "data" / "processed"
DATABASE_DIR = BASE_DIR / "database"

DATABASE_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DATABASE_DIR / "youtube_analytics.db"

# 2. Read the cleaned CSV files
videos = pd.read_csv(
    PROCESSED_DIR / "video_performance.csv"
)

daily_video = pd.read_csv(
    PROCESSED_DIR / "daily_video_subscribers.csv"
)

daily_channel = pd.read_csv(
    PROCESSED_DIR / "daily_channel_subscribers.csv"
)

# 3. Remove the completely empty revenue column
videos = videos.drop(columns=["revenue_inr"])

# 4. Connect to SQLite
connection = sqlite3.connect(DB_PATH)

try:
    # 5. Load each dataset into its own SQL table
    videos.to_sql(
        "video_performance",
        connection,
        if_exists="replace",
        index=False
    )

    daily_video.to_sql(
        "daily_video_subscribers",
        connection,
        if_exists="replace",
        index=False
    )

    daily_channel.to_sql(
        "daily_channel_subscribers",
        connection,
        if_exists="replace",
        index=False
    )

    # 6. Verify the records were loaded
    cursor = connection.cursor()

    tables = [
        "video_performance",
        "daily_video_subscribers",
        "daily_channel_subscribers"
    ]

    print("DATABASE LOADING COMPLETED")

    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]

        print(f"{table}: {count} records")

finally:
    connection.close()

print("\nDatabase saved at:", DB_PATH)
