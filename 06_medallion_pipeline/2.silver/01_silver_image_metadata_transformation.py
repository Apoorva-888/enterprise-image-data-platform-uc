# Enterprise Image Data Platform
# Module: Silver Layer - Image Metadata Transformation


from pyspark.sql import functions as F
from pyspark.sql.window import Window

# Source and target configuration
SOURCE_TABLE = "image_platform_dev.bronze.raw_image_metadata"
TARGET_TABLE = "image_platform_dev.silver.clean_image_metadata"

print("Enterprise Image Data Platform")
print("Silver transformation pipeline initialized")
print(f"Source table: {SOURCE_TABLE}")
print(f"Target table: {TARGET_TABLE}")



# 1. READ BRONZE SOURCE DATA
# Read raw image metadata from the Unity Catalog Bronze table.
bronze_df = spark.table(SOURCE_TABLE)
# Display the source data for inspection.
print(f"Bronze record count: {bronze_df.count()}")
display(bronze_df)

bronze_df = spark.table(SOURCE_TABLE)
print(f"Bronze record count: {bronze_df.count()}")
display(bronze_df)

# Standardize metadata values for consistent downstream processing.
silver_standardized_df = (
    bronze_df
    .withColumn("file_format", F.upper(F.trim(F.col("file_format"))))
    .withColumn("camera_make", F.initcap(F.trim(F.col("camera_make"))))
    .withColumn("location_country", F.upper(F.trim(F.col("location_country"))))
    .withColumn("client_id", F.upper(F.trim(F.col("client_id"))))
    .withColumn("user_id", F.upper(F.trim(F.col("user_id"))))
    .withColumn("source_system", F.lower(F.trim(F.col("source_system"))))
)

display(silver_standardized_df)

# Retain records with mandatory identifiers and valid image dimensions and file size.
silver_valid_df = silver_standardized_df.filter(
    F.col("image_id").isNotNull()
    & (F.trim(F.col("image_id")) != "")
    & F.col("client_id").isNotNull()
    & F.col("user_id").isNotNull()
    & (F.col("width") > 0)
    & (F.col("height") > 0)
    & (F.col("file_size_bytes") > 0)
)

silver_invalid_df = silver_standardized_df.subtract(silver_valid_df)

print(f"Valid records: {silver_valid_df.count()}")
print(f"Invalid records: {silver_invalid_df.count()}")

display(silver_valid_df)

# Keep the latest record for each client and image combination.
dedup_window = Window.partitionBy("client_id", "image_id").orderBy(
    F.col("ingestion_timestamp").desc()
)

silver_deduplicated_df = (
    silver_valid_df
    .withColumn("row_num", F.row_number().over(dedup_window))
    .filter(F.col("row_num") == 1)
    .drop("row_num")
)

print(f"Records after deduplication: {silver_deduplicated_df.count()}")

display(silver_deduplicated_df)

# Track when each record was processed by the Silver pipeline.
silver_final_df = silver_deduplicated_df.withColumn(
    "silver_processed_timestamp",
    F.current_timestamp()
)

print(f"Final Silver record count: {silver_final_df.count()}")

display(silver_final_df)

# Persist cleansed and deduplicated records in the Silver layer.
silver_final_df.write \
    .format("delta") \
    .mode("overwrite") \
    .option("overwriteSchema", "true") \
    .saveAsTable(TARGET_TABLE)

print(f"Silver table successfully created: {TARGET_TABLE}")



##Important: 
# silver_final_df is a PySpark DataFrame in memory. The persistent Unity Catalog table is image_platform_dev.silver.clean_image_metadata.