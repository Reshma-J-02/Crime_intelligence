from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Cleaning").getOrCreate()

df = spark.read.json("data/bronze/crime/crime_data.json")

df_clean = df.dropDuplicates()

df_clean.write.mode("overwrite").parquet("data/silver/crime")

print("Silver layer created!")