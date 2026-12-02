
from pathlib import Path
import pandas as pd

# 1. Define project folders
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# 2. Load the original CSV files
videos = pd.read_csv(RAW_DIR / "Table data.csv")
daily_video = pd.read_csv(RAW_DIR / "Chart data.csv")
daily_channel = pd.read_csv(RAW_DIR / "Totals.csv")

# 3. Clean video performance data
# Remove the summary row
videos = videos[videos["Content"] != "Total"].copy()

# Convert publish date into datetime
videos["Video publish time"] = pd.to_datetime(
    videos["Video publish time"],
    format="%b %d, %Y",
    errors="coerce"
)

# Rename columns for easier SQL use
videos = videos.rename(columns={
    "Content": "video_id",
    "Video title": "video_title",
    "Video publish time": "publish_date",
    "Duration": "duration_seconds",
    "Subscribers gained": "subscribers_gained",
    "Subscribers lost": "subscribers_lost",
    "Likes": "likes",
    "Comments added": "comments",
    "Shares": "shares",
    "Earned revenue (INR)": "revenue_inr",
    "Views": "views",
    "Watch time (hours)": "watch_time_hours",
    "Subscribers": "net_subscribers",
    "Average view duration": "avg_view_duration",
    "Thumbnail impressions": "impressions",
    "Thumbnail click-through rate (%)": "ctr_percent"
})

# Convert average view duration into seconds
videos["avg_view_duration_seconds"] = (
    pd.to_timedelta(videos["avg_view_duration"], errors="coerce")
    .dt.total_seconds()
)

# Calculate engagement rate and subscriber conversion rate
videos["engagement_rate_percent"] = (
    (videos["likes"] + videos["comments"] + videos["shares"])
    / videos["views"].replace(0, pd.NA) * 100
)

videos["subscriber_conversion_percent"] = (
    videos["subscribers_gained"]
    / videos["views"].replace(0, pd.NA) * 100
)

# 4. Clean daily video subscriber data
daily_video["Date"] = pd.to_datetime(
    daily_video["Date"], errors="coerce"
)

daily_video = daily_video.rename(columns={
    "Date": "date",
    "Content": "video_id",
    "Video title": "video_title",
    "Video publish time": "publish_date",
    "Duration": "duration_seconds",
    "Subscribers gained": "subscribers_gained"
})

daily_video["publish_date"] = pd.to_datetime(
    daily_video["publish_date"],
    format="%b %d, %Y",
    errors="coerce"
)

# 5. Clean daily channel subscriber data
daily_channel["Date"] = pd.to_datetime(
    daily_channel["Date"], errors="coerce"
)

daily_channel = daily_channel.rename(columns={
    "Date": "date",
    "Subscribers gained": "subscribers_gained"
})

# 6. Save the cleaned datasets
videos.to_csv(PROCESSED_DIR / "video_performance.csv", index=False)
daily_video.to_csv(PROCESSED_DIR / "daily_video_subscribers.csv", index=False)
daily_channel.to_csv(PROCESSED_DIR / "daily_channel_subscribers.csv", index=False)

# 7. Display a simple data quality report
print("DATA CLEANING COMPLETED")

print("\nVideo Performance:", videos.shape)
print("Daily Video Subscribers:", daily_video.shape)
print("Daily Channel Subscribers:", daily_channel.shape)

print("\nMissing values in video data:")
print(videos.isnull().sum())

print("\nCleaned files saved to:", PROCESSED_DIR)
