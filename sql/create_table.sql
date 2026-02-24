CREATE TABLE IF NOT EXISTS youtube_videos (
    video_id VARCHAR(255),
    title TEXT,
    channel_title VARCHAR(255),
    category_id INT,
    views BIGINT,
    likes BIGINT,
    dislikes BIGINT,
    comment_count BIGINT,
    publish_time DATETIME,
    trending_date DATE,
    PRIMARY KEY (video_id, trending_date)
);

CREATE TABLE IF NOT EXISTS dim_channel (
    channel_id INT AUTO_INCREMENT PRIMARY KEY,
    channel_title VARCHAR(255) UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_category (
    category_id INT PRIMARY KEY
);

CREATE TABLE IF NOT EXISTS dim_date (
    date_id DATE PRIMARY KEY,
    year INT,
    month INT,
    day INT
);

CREATE TABLE IF NOT EXISTS fact_videos (
    video_id VARCHAR(255),
    channel_id INT,
    category_id INT,
    views BIGINT,
    likes BIGINT,
    dislikes BIGINT,
    comment_count BIGINT,
    publish_time DATETIME,
    trending_date DATE,
    PRIMARY KEY (video_id, trending_date),
    FOREIGN KEY (channel_id) REFERENCES dim_channel(channel_id),
    FOREIGN KEY (category_id) REFERENCES dim_category(category_id),
    FOREIGN KEY (trending_date) REFERENCES dim_date(date_id)
);