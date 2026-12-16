-- Verify record counts across all five Gold analytics tables.
SELECT 'client_image_analytics' AS table_name, COUNT(*) AS record_count
FROM image_platform_dev.gold.client_image_analytics
UNION ALL
SELECT 'image_format_analytics', COUNT(*)
FROM image_platform_dev.gold.image_format_analytics
UNION ALL
SELECT 'country_image_analytics', COUNT(*)
FROM image_platform_dev.gold.country_image_analytics
UNION ALL
SELECT 'daily_image_ingestion', COUNT(*)
FROM image_platform_dev.gold.daily_image_ingestion
UNION ALL
SELECT 'platform_summary', COUNT(*)
FROM image_platform_dev.gold.platform_summary;

-- Review client-level image and storage metrics.
SELECT *
FROM image_platform_dev.gold.client_image_analytics
ORDER BY client_id;

-- Review image distribution and storage metrics by client and file format.
SELECT *
FROM image_platform_dev.gold.image_format_analytics
ORDER BY client_id, file_format;

-- Review image distribution and client counts by country.
SELECT *
FROM image_platform_dev.gold.country_image_analytics
ORDER BY location_country;

-- Review daily image ingestion volume and storage by client.
SELECT *
FROM image_platform_dev.gold.daily_image_ingestion
ORDER BY ingestion_date, client_id;

-- Review overall image platform business metrics.
SELECT *
FROM image_platform_dev.gold.platform_summary;