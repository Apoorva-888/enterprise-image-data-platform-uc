-- Verify Silver table structure and metadata.
DESCRIBE TABLE image_platform_dev.silver.clean_image_metadata;

-- Verify total records.
SELECT COUNT(*) AS silver_record_count
FROM image_platform_dev.silver.clean_image_metadata;

-- Verify data quality and deduplication
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT CONCAT(client_id, '|', image_id)) AS unique_images,
    COUNT_IF(image_id IS NULL) AS null_image_ids,
    COUNT_IF(client_id IS NULL) AS null_client_ids,
    COUNT_IF(width <= 0 OR height <= 0) AS invalid_dimensions,
    COUNT_IF(file_size_bytes <= 0) AS invalid_file_sizes
FROM image_platform_dev.silver.clean_image_metadata;

-- Verify records by client.
SELECT
    client_id,
    COUNT(*) AS image_count
FROM image_platform_dev.silver.clean_image_metadata
GROUP BY client_id
ORDER BY client_id;

-- Verify uniqueness of client and image combinations.
SELECT
    client_id,
    image_id,
    COUNT(*) AS duplicate_count
FROM image_platform_dev.silver.clean_image_metadata
GROUP BY client_id, image_id
HAVING COUNT(*) > 1;

-- Verify mandatory fields and image attributes.
SELECT
    COUNT_IF(image_id IS NULL) AS null_image_ids,
    COUNT_IF(client_id IS NULL) AS null_client_ids,
    COUNT_IF(width <= 0 OR height <= 0) AS invalid_dimensions,
    COUNT_IF(file_size_bytes <= 0) AS invalid_file_sizes
FROM image_platform_dev.silver.clean_image_metadata;