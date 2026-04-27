from pyspark.sql import SparkSession
from pyspark.sql.functions import count

spark = SparkSession.builder.appName("Aggregation").getOrCreate()

df = spark.read.parquet("data/silver/crime")

result = df.groupBy("category").agg(count("*").alias("total_crimes"))

result.write.mode("overwrite").parquet("data/gold/crime_summary")

print("Gold layer created!")