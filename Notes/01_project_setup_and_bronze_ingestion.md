# Enterprise Image Data Platform — Project Setup & Bronze Ingestion

## 1. Project Overview

**Project:** Enterprise Image Data Platform with Unity Catalog  
**Cloud Platform:** Databricks  
**Workspace Edition:** Databricks Free Edition  
**Processing Engine:** Apache Spark / PySpark  
**Storage Format:** Delta Lake  
**Version Control:** GitHub  
**Architecture:** Medallion Architecture (Bronze → Silver → Gold)

The objective is to build an enterprise-style image metadata platform demonstrating Unity Catalog, data governance, access management, data engineering pipelines, monitoring, performance optimization and CI/CD.

All project data is synthetic and created for demonstration purposes.

## 2. GitHub Repository Setup

Created the GitHub repository:

`enterprise-image-data-platform-uc`

Established the following project structure:

- `01_metastore_catalogs/` — Metastore and catalog management.
- `02_storage_management/` — Storage credentials, external locations, tables and volumes.
- `03_identity_access_management/` — Users, groups, ownership and permissions.
- `04_data_governance/` — Row filters, column masks, governed tags and ABAC.
- `05_data_objects/` — Tables, views, functions and other data objects.
- `06_medallion_pipeline/` — Bronze, Silver and Gold data pipelines.
- `07_lineage_monitoring/` — Lineage, audit logs and monitoring.
- `08_data_sharing_federation/` — Delta Sharing, Clean Rooms and Federation.
- `09_performance_maintenance/` — Optimization, maintenance and constraints.
- `10_migration/` — Hive Metastore migration and validation.
- `architecture/` — Architecture and design documentation.
- `resources/` — Supporting project resources.
- `tests/` — Data pipeline tests.
- `.github/workflows/` — GitHub Actions workflows.
- `Notes/` — Project implementation notes.

## 3. Databricks Workspace Setup

Created and accessed a Databricks Free Edition workspace.

Connected the GitHub repository through Databricks Git folders.

Repository location in Databricks:

`Workspace → Users → User Email → enterprise-image-data-platform-uc`

Verified that the project files were accessible inside Databricks.

**Environment consideration:** Databricks Free Edition has feature and infrastructure limitations compared with enterprise Azure Databricks deployments. Unsupported capabilities will be documented separately.

## 4. Unity Catalog Implementation

### 4.1 Development Catalog

Created the development catalog: image_platform_dev

### 4.2 Medallion Schemas

Created three schemas: image_platform_dev.bronze , image_platform_dev.silver , image_platform_dev.gold .

Architecture:

- Bronze — Raw image metadata.
- Silver — Cleansed and standardized image metadata.
- Gold — Business-ready analytics data.

### 4.3 Bronze Delta Table

Created the first Unity Catalog managed Delta table:

`image_platform_dev.bronze.raw_image_metadata`

Table columns:

| Column | Data Type |
|---|---|
| image_id | STRING |
| client_id | STRING |
| user_id | STRING |
| capture_timestamp | TIMESTAMP |
| file_format | STRING |
| width | INT |
| height | INT |
| file_size_bytes | BIGINT |
| camera_make | STRING |
| location_country | STRING |
| is_favorite | BOOLEAN |
| source_system | STRING |
| ingestion_timestamp | TIMESTAMP |

The table stores raw image metadata from multiple client applications.

## 5. Bronze Ingestion Pipeline

Created the PySpark source file:

`06_medallion_pipeline/bronze/01_bronze_image_metadata_ingestion.py`

### 5.1 Pipeline Initialization

Imported PySpark functions and data types.

Configured the target Unity Catalog table:

```python
CATALOG = "image_platform_dev"
SCHEMA = "bronze"
TABLE = "raw_image_metadata"

TARGET_TABLE = f"{CATALOG}.{SCHEMA}.{TABLE}"
```

### 5.2 Synthetic Source Data

Created synthetic image metadata for three clients:

- CLIENT_A
- CLIENT_B
- CLIENT_C

Generated five sample image records containing:

- Image and user identifiers.
- Client identifiers.
- Capture timestamps.
- Image formats.
- Image dimensions.
- File sizes.
- Camera manufacturers.
- Country information.
- Favorite indicators.
- Source system information.

### 5.3 Schema Enforcement

Defined an explicit PySpark StructType schema to enforce source column data types.

Converted capture timestamps using:

```python
F.to_timestamp("capture_timestamp")
```

Added ingestion timestamps using:

```python
F.current_timestamp()
```

### 5.4 Delta Lake Write Operation

Implemented batch ingestion into Unity Catalog:

```python
(
    source_df.write
    .format("delta")
    .mode("append")
    .saveAsTable(TARGET_TABLE)
)
```

The pipeline uses append mode to insert incoming records into the Bronze Delta table.

## 6. Execution Status

Executed the Python source file inside Databricks through the connected Git folder.

**Execution result:** Successful — no execution errors reported.

Expected initial ingestion volume:
- Total records: 5
- Distinct clients: 3
- Distinct image IDs: 5

Record-level verification should be done

## 7. Current Implementation Status

| Component | Status |
|---|---|
| GitHub repository | Created |
| Project folder structure | Created |
| Databricks workspace | Accessible |
| GitHub integration | Connected |
| Development catalog | Created |
| Bronze schema | Created |
| Silver schema | Created |
| Gold schema | Created |
| Bronze Delta table | Created |
| Synthetic source data | Implemented |
| PySpark ingestion logic | Implemented |
| Databricks execution | Successful |
| SQL record verification | Pending confirmation |

## 8. Next Implementation Steps

1. Verify Bronze table record counts and data.
2. Implement Silver data cleansing and standardization.
3. Implement duplicate detection and deduplication.
4. Add data quality validation.
5. Implement Gold business-level aggregations.
6. Add incremental ingestion and schema evolution.
7. Implement Unity Catalog security and governance.
8. Add lineage, audit and monitoring.
9. Implement performance optimization.
10. Build CI/CD using Databricks Asset Bundles and GitHub Actions.

---

**Project documentation note:** This document records the initial implementation. Each subsequent module will be documented as it is developed, executed and validated.