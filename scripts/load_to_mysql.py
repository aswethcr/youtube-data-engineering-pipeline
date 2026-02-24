import pandas as pd
import mysql.connector
from mysql.connector import Error
import os

conn = None

try:
    # Get absolute path to project root
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(base_dir, "data/processed/cleaned_youtube.csv")

    print("Reading file from:", file_path)

    # Connect to MySQL
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password_here",   # <-- CHANGE THIS
        database="youtube_project"
    )

    if conn.is_connected():
        print("Connected to MySQL")

    cursor = conn.cursor()

    # Read CSV
    df = pd.read_csv(file_path)

    # Select required columns only
    df = df[[
        "video_id",
        "title",
        "channel_title",
        "category_id",
        "views",
        "likes",
        "dislikes",
        "comment_count",
        "publish_time",
        "trending_date"
    ]]

    # ============================
    # Fix and Validate Dates
    # ============================

    # Convert trending_date safely
    df["trending_date"] = pd.to_datetime(
        df["trending_date"],
        format="%y.%d.%m",
        errors="coerce"
    )

    # Remove invalid dates
    before_rows = len(df)
    df = df.dropna(subset=["trending_date"])
    after_rows = len(df)

    print(f"Removed {before_rows - after_rows} rows due to invalid trending_date")

    # Format dates for MySQL
    df["trending_date"] = df["trending_date"].dt.strftime("%Y-%m-%d")
    df["publish_time"] = pd.to_datetime(
        df["publish_time"],
        errors="coerce"
    ).dt.strftime("%Y-%m-%d %H:%M:%S")

    # Convert dataframe to tuples
    data = [tuple(row) for row in df.values]

    insert_query = """
        INSERT INTO youtube_videos 
        (video_id, title, channel_title, category_id, views, likes, dislikes, comment_count, publish_time, trending_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            title = VALUES(title),
            channel_title = VALUES(channel_title),
            category_id = VALUES(category_id),
            views = VALUES(views),
            likes = VALUES(likes),
            dislikes = VALUES(dislikes),
            comment_count = VALUES(comment_count),
            publish_time = VALUES(publish_time),
            trending_date = VALUES(trending_date);
    """

    cursor.executemany(insert_query, data)
    conn.commit()

    print("Data loaded successfully!")

except Error as e:
    print("MySQL Error:", e)

except Exception as ex:
    print("General Error:", ex)

finally:
    if conn is not None and conn.is_connected():
        cursor.close()
        conn.close()
        print("MySQL connection closed")