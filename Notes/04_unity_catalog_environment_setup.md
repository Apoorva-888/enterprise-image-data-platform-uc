# Unity Catalog – Environment Setup

## 1. Objective
Established a multi-environment catalog structure for the Enterprise Image Data Platform using Unity Catalog.

## 2. Environment Catalogs

| Environment | Catalog | Status |
|---|---|---|
| Development | `image_platform_dev` | Created and implemented |
| Staging | `image_platform_staging` | Created |
| Production | `image_platform_prod` | Created |

## 3. Schema Structure

Each environment contains three Medallion schemas:

- `bronze` – Raw data layer
- `silver` – Cleansed and standardized data layer
- `gold` – Business-ready analytics layer

All catalog and schema creation was verified in Databricks.

## 4. Repository Files

| File | Purpose |
|---|---|
| `01_metastore_catalogs/catalog_management.sql` | Creates and verifies environment catalogs |
| `01_metastore_catalogs/schema_management.sql` | Creates and verifies Bronze, Silver, and Gold schemas |

## 5. Implementation Status

**Status: Completed and verified in Databricks Free Edition.**

Development contains the implemented Bronze, Silver, and Gold pipelines. Staging and Production currently contain the catalog and schema structures; their data pipelines have not yet been deployed.

## 6. GitHub Status

Catalog and schema management SQL files have been committed and pushed to the `main` branch.

## 7. Platform Note

This setup was executed using Databricks Free Edition. Environment-specific deployment, enterprise identity controls, and production governance will be addressed separately.