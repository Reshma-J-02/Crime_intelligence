from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Validation").getOrCreate()

df = spark.read.parquet("data/silver/crime")

print("Checking null values")
df.show(5)