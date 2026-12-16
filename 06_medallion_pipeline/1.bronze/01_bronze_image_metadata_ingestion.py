
from pyspark.sql import functions as F
from pyspark.sql.types import (
    StructType,
    StructField,
    StringType,
    IntegerType,
    LongType,
    BooleanType,
    TimestampType
)

# Project configuration
CATALOG = "image_platform_dev"
SCHEMA = "bronze"
TABLE = "raw_image_metadata"

TARGET_TABLE = f"{CATALOG}.{SCHEMA}.{TABLE}"

print("Enterprise Image Data Platform")
print("Bronze ingestion pipeline initialized")
print(f"Target table: {TARGET_TABLE}")



# Synthetic source data for multiple clients

sample_data = [
    ("IMG1001", "CLIENT_A", "USER101", "2026-12-01 09:15:00", "JPEG", 4000, 3000, 2500000, "Canon", "UAE", True, "mobile_app"),
    ("IMG1002", "CLIENT_A", "USER102", "2026-12-01 10:30:00", "PNG", 1920, 1080, 1800000, "Apple", "India", False, "mobile_app"),
    ("IMG1003", "CLIENT_B", "USER201", "2026-12-02 11:45:00", "HEIC", 4032, 3024, 3200000, "Apple", "UAE", True, "web_app"),
    ("IMG1004", "CLIENT_B", "USER202", "2026-12-02 14:20:00", "JPEG", 3840, 2160, 2800000, "Samsung", "UK", False, "mobile_app"),
    ("IMG1005", "CLIENT_C", "USER301", "2026-12-03 08:10:00", "WEBP", 1600, 900, 900000, "Google", "India", True, "api"),
]

source_schema = StructType([
    StructField("image_id", StringType(), False),
    StructField("client_id", StringType(), True),
    StructField("user_id", StringType(), True),
    StructField("capture_timestamp", StringType(), True),
    StructField("file_format", StringType(), True),
    StructField("width", IntegerType(), True),
    StructField("height", IntegerType(), True),
    StructField("file_size_bytes", LongType(), True),
    StructField("camera_make", StringType(), True),
    StructField("location_country", StringType(), True),
    StructField("is_favorite", BooleanType(), True),
    StructField("source_system", StringType(), True),
])

source_df = spark.createDataFrame(sample_data, source_schema)

source_df = (
    source_df
    .withColumn(
        "capture_timestamp",
        F.to_timestamp("capture_timestamp")
    )
    .withColumn(
        "ingestion_timestamp",
        F.current_timestamp()
    )
)

display(source_df)


# Write raw image metadata into Bronze Delta table

(
    source_df.write
    .format("delta")
    .mode("append")
    .saveAsTable(TARGET_TABLE)
)

print(f"Successfully ingested {source_df.count()} records")
print(f"Target table: {TARGET_TABLE}")
