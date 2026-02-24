SELECT 
    dc.channel_title,
    SUM(f.views) AS total_views
FROM fact_videos f
JOIN dim_channel dc 
    ON f.channel_id = dc.channel_id
GROUP BY dc.channel_title
ORDER BY total_views DESC
LIMIT 10;

SELECT 
    video_id,
    MAX(views) AS max_views
FROM fact_videos
GROUP BY video_id
ORDER BY max_views DESC
LIMIT 10;



-- ============================================
-- 3️⃣ Monthly Trending Volume
-- ============================================

SELECT 
    dd.year,
    dd.month,
    COUNT(*) AS total_trending_videos
FROM fact_videos f
JOIN dim_date dd
    ON f.trending_date = dd.date_id
GROUP BY dd.year, dd.month
ORDER BY dd.year, dd.month;

SELECT 
    f.category_id,
    ROUND(AVG((f.likes + f.comment_count) / f.views * 100), 2) AS avg_engagement_percent
FROM fact_videos f
WHERE f.views > 0
GROUP BY f.category_id
ORDER BY avg_engagement_percent DESC;

SELECT 
    f.trending_date,
    ROUND(AVG(f.views), 2) AS avg_views
FROM fact_videos f
GROUP BY f.trending_date
ORDER BY f.trending_date;

SELECT 
    video_id,
    COUNT(*) AS days_trended
FROM fact_videos
GROUP BY video_id
ORDER BY days_trended DESC
LIMIT 10;