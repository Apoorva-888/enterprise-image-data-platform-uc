# Silver Layer – Data Cleansing and Transformation

## 1. Objective
The Silver layer transforms raw image metadata from the Bronze layer into cleansed, standardized, and deduplicated records.

## 2. Source and Target

| Property | Value |
|---|---|
| Source catalog | image_platform_dev |
| Source schema | bronze |
| Source table | raw_image_metadata |
| Target catalog | image_platform_dev |
| Target schema | silver |
| Target table | clean_image_metadata |
| Storage format | Delta Lake |

## 3. Implementation

The transformation pipeline includes:

- Reading raw records from the Bronze table.
- Standardizing metadata fields using trimming and case normalization.
- Identifying records that fail mandatory-field and image-attribute validation.
- Deduplicating records using the composite business key `client_id` and `image_id`.
- Retaining the latest ingested record for each business key.
- Adding `silver_processed_timestamp` to track Silver processing time.
- Writing the final DataFrame to the managed Silver Delta table.

## 4. Data Quality Rules

| Validation | Rule |
|---|---|
| Image ID | Must not be NULL or blank |
| Client ID | Must not be NULL |
| User ID | Must not be NULL |
| Width | Must be greater than zero |
| Height | Must be greater than zero |
| File size | Must be greater than zero |
| Duplicate records | Remove duplicates using client ID and image ID |

## 5. Execution and Validation Results

| Validation | Expected Result | Actual Result | Status |
|---|---:|---:|---|
| Bronze source records | 5 | 5 | Passed |
| Silver target records | 5 | 5 | Passed |
| Unique image records | 5 | 5 | Passed |
| Null image IDs | 0 | 0 | Passed |
| Null client IDs | 0 | 0 | Passed |
| Invalid dimensions | 0 | 0 | Passed |
| Invalid file sizes | 0 | 0 | Passed |
| Duplicate records | 0 | 0 | Passed |

## 6. Source Code References

| File | Purpose |
|---|---|
| `06_medallion_pipeline/2.silver/01_silver_image_metadata_transformation.py` | Silver transformation and Delta table write |
| `06_medallion_pipeline/2.silver/02_silver_table_validation.sql` | Silver table and data-quality validation |

## 7. Implementation Status

**Status: Completed and validated in Databricks Free Edition.**

The Silver layer successfully reads Bronze records, applies standardization and data-quality checks, removes duplicates, and persists the final records in Unity Catalog.

## 8. Next Implementation Steps

1. Implement Gold-layer business aggregations.
2. Create business-ready analytical tables.
3. Validate Gold-layer outputs.
4. Document end-to-end Bronze-to-Silver-to-Gold lineage.

## 9. Platform Note

This implementation was executed using Databricks Free Edition. Enterprise-only capabilities are documented separately and are not represented as deployed functionality.