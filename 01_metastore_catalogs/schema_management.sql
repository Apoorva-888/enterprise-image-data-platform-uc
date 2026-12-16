-- Create schemas in Development.
CREATE SCHEMA IF NOT EXISTS image_platform_dev.bronze;
CREATE SCHEMA IF NOT EXISTS image_platform_dev.silver;
CREATE SCHEMA IF NOT EXISTS image_platform_dev.gold;

-- Create schemas in Staging.
CREATE SCHEMA IF NOT EXISTS image_platform_staging.bronze;
CREATE SCHEMA IF NOT EXISTS image_platform_staging.silver;
CREATE SCHEMA IF NOT EXISTS image_platform_staging.gold;

-- Create schemas in Production.
CREATE SCHEMA IF NOT EXISTS image_platform_prod.bronze;
CREATE SCHEMA IF NOT EXISTS image_platform_prod.silver;
CREATE SCHEMA IF NOT EXISTS image_platform_prod.gold;

-- Verify environment schemas.
SHOW SCHEMAS IN image_platform_dev;
SHOW SCHEMAS IN image_platform_staging;
SHOW SCHEMAS IN image_platform_prod;