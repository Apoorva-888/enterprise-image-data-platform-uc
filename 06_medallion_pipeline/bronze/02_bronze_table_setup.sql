
-- Enterprise Image Data Platform
-- Module: Bronze Layer - Unity Catalog Setup
-- Purpose: Create catalog, schemas, Bronze Delta table
--          and execute validation queries.

-- 1. CATALOG CREATION
-- Create the development catalog for the image data platform.
-- This catalog acts as the top-level namespace for project data.

CREATE CATALOG IF NOT EXISTS image_platform_dev
COMMENT 'Development catalog for Enterprise Image Data Platform';

-- Verify that the catalog has been created successfully.

SHOW CATALOGS;



-- 2. SCHEMA CREATION

-- Bronze: Stores raw ingested image metadata.

CREATE SCHEMA IF NOT EXISTS image_platform_dev.bronze
COMMENT 'Raw image metadata ingestion layer';

-- Silver: Stores cleansed and standardized image metadata.

CREATE SCHEMA IF NOT EXISTS image_platform_dev.silver
COMMENT 'Cleansed and standardized image metadata layer';

-- Gold: Stores business-ready and aggregated analytics data.

CREATE SCHEMA IF NOT EXISTS image_platform_dev.gold
COMMENT 'Business-ready image analytics layer';

-- Verify the schemas created under the development catalog.

SHOW SCHEMAS IN image_platform_dev;


-- 3. BRONZE DELTA TABLE CREATION
-- Create a managed Delta table to store raw image metadata
-- received from multiple client applications.
-- The table uses an explicit schema to maintain consistency
-- across incoming source records.

CREATE TABLE IF NOT EXISTS image_platform_dev.bronze.raw_image_metadata (
    image_id STRING NOT NULL,
    client_id STRING,
    user_id STRING,
    capture_timestamp TIMESTAMP,
    file_format STRING,
    width INT,
    height INT,
    file_size_bytes BIGINT,
    camera_make STRING,
    location_country STRING,
    is_favorite BOOLEAN,
    source_system STRING,
    ingestion_timestamp TIMESTAMP
)
USING DELTA
COMMENT 'Raw ingested image metadata from multiple client applications';

-- 4. TABLE STRUCTURE VALIDATION
-- Inspect the table schema, column names and data types.

DESCRIBE TABLE image_platform_dev.bronze.raw_image_metadata;

-- 5. RECORD COUNT VALIDATION
-- Verify the total number of records ingested into the Bronze table.

SELECT COUNT(*) AS total_records
FROM image_platform_dev.bronze.raw_image_metadata;

-- 6. CLIENT-LEVEL DATA VALIDATION
-- Analyze image distribution across clients.
-- Also calculate the number of distinct users per client.

SELECT
    client_id,
    COUNT(*) AS total_images,
    COUNT(DISTINCT user_id) AS unique_users
FROM image_platform_dev.bronze.raw_image_metadata
GROUP BY client_id
ORDER BY client_id;

-- 7. RECORD-LEVEL DATA VALIDATION
-- Retrieve all ingested image metadata records.
-- Order the output by image_id for easier inspection.

SELECT *
FROM image_platform_dev.bronze.raw_image_metadata
ORDER BY image_id;

-- END OF BRONZE TABLE SETUP AND VALIDATION