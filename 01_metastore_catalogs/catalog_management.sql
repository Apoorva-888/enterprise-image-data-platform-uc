-- Create environment catalogs.
CREATE CATALOG IF NOT EXISTS image_platform_dev
COMMENT 'Development catalog for Enterprise Image Data Platform';

CREATE CATALOG IF NOT EXISTS image_platform_staging
COMMENT 'Staging catalog for Enterprise Image Data Platform';

CREATE CATALOG IF NOT EXISTS image_platform_prod
COMMENT 'Production catalog for Enterprise Image Data Platform';

-- Verify available catalogs.
SHOW CATALOGS;