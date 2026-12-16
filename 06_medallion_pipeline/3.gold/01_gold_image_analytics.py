from pyspark.sql import functions as F

SOURCE_TABLE = "image_platform_dev.silver.clean_image_metadata"
TARGET_TABLE = "image_platform_dev.gold.image_analytics"

print("Enterprise Image Data Platform")
print("Gold analytics pipeline initialized")
print(f"Source table: {SOURCE_TABLE}")
print(f"Target table: {TARGET_TABLE}")

silver_df = spark.table(SOURCE_TABLE)
print(f"Silver record count: {silver_df.count()}")
display(silver_df)

#Create client-level image analytics - We'll start with a business aggregation: image volume, total storage consumption, average image dimensions, and favorite image count per client.
# Generate image usage metrics for each client.
gold_client_analytics_df = (
    silver_df
    .groupBy("client_id")
    .agg(
        F.countDistinct("image_id").alias("total_images"),
        F.sum("file_size_bytes").alias("total_storage_bytes"),
        F.round(F.avg("width"), 2).alias("avg_image_width"),
        F.round(F.avg("height"), 2).alias("avg_image_height"),
        F.sum(F.when(F.col("is_favorite") == True, 1).otherwise(0)).alias("favorite_images")
    )
)
display(gold_client_analytics_df)

# Analyze image format distribution across clients.
gold_format_analytics_df = (
    silver_df
    .groupBy("client_id", "file_format")
    .agg(
        F.countDistinct("image_id").alias("total_images"),
        F.sum("file_size_bytes").alias("total_storage_bytes"),
        F.round(F.avg("file_size_bytes"), 2).alias("avg_file_size_bytes")
    )
)
display(gold_format_analytics_df)

# Analyze image distribution and storage usage by country.
gold_country_analytics_df = (
    silver_df
    .groupBy("location_country")
    .agg(
        F.countDistinct("image_id").alias("total_images"),
        F.sum("file_size_bytes").alias("total_storage_bytes"),
        F.countDistinct("client_id").alias("total_clients")
    )
)
display(gold_country_analytics_df)

# Aggregate image ingestion activity by date and client.
gold_daily_ingestion_df = (
    silver_df
    .withColumn("ingestion_date", F.to_date("ingestion_timestamp"))
    .groupBy("ingestion_date", "client_id")
    .agg(
        F.countDistinct("image_id").alias("total_images"),
        F.sum("file_size_bytes").alias("total_storage_bytes")
    )
)
display(gold_daily_ingestion_df)

# Calculate overall image platform metrics.
gold_platform_summary_df = (
    silver_df
    .agg(
        F.countDistinct("image_id").alias("total_images"),
        F.countDistinct("client_id").alias("total_clients"),
        F.sum("file_size_bytes").alias("total_storage_bytes"),
        F.round(F.avg("file_size_bytes"), 2).alias("avg_file_size_bytes"),
        F.sum(F.when(F.col("is_favorite") == True, 1).otherwise(0)).alias("favorite_images")
    )
)
display(gold_platform_summary_df)

# Persist business-ready analytics in the Gold layer.
gold_client_analytics_df.write.format("delta").mode("overwrite").saveAsTable("image_platform_dev.gold.client_image_analytics")
gold_format_analytics_df.write.format("delta").mode("overwrite").saveAsTable("image_platform_dev.gold.image_format_analytics")
gold_country_analytics_df.write.format("delta").mode("overwrite").saveAsTable("image_platform_dev.gold.country_image_analytics")
gold_daily_ingestion_df.write.format("delta").mode("overwrite").saveAsTable("image_platform_dev.gold.daily_image_ingestion")
gold_platform_summary_df.write.format("delta").mode("overwrite").saveAsTable("image_platform_dev.gold.platform_summary")
print("Gold analytics tables successfully created.")