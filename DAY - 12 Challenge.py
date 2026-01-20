# Databricks notebook source
# MAGIC %md
# MAGIC # Task 01:- Train simple regression model

# COMMAND ----------

# Load ML_features DataFrame
ML_features = spark.table("databricks_challenge.gold.ML_features")

ML_features.show(5)

# COMMAND ----------

# assemble features
from pyspark.ml.feature import VectorAssembler

feature_cols = [
    "qty",
    "order_month",
    "total_price",
    "revenue_per_item"
]

assembler = VectorAssembler(
    inputCols=feature_cols,
    outputCol="features"
)

final_df = assembler.transform(ML_features).select("features", "total_price")
# DBTITLE 1

# COMMAND ----------

#train test split
train_df, test_df, = final_df.randomSplit([0.8,0.2], seed=42)

# COMMAND ----------

# train regression model
from pyspark.ml.regression import LinearRegression

lr = LinearRegression(
    featuresCol= "features",
    labelCol = "total_price"
)

ML_model = lr.fit(train_df)

# COMMAND ----------

# MAGIC %md
# MAGIC # Task 02:- Log parameters, metrics, model

# COMMAND ----------

import mlflow
with mlflow.start_run():
    mlflow.log_param("model_type", "LinearRegression")
    mlflow.log_param("train_split", 0.8)
    mlflow.log_metric("rmse", rmse)

# Model logging skipped due to serverless restrictions

# COMMAND ----------

# MAGIC %md
# MAGIC # Task 04:- Compare runs

# COMMAND ----------

from pyspark.ml.regression import LinearRegression
import mlflow

lr_2 = LinearRegression(
    featuresCol="features",
    labelCol="total_price",
    maxIter=20
)

model_2 = lr_2.fit(train_df)

pred_2 = model_2.transform(test_df)
rmse_2 = evaluator.evaluate(pred_2)

with mlflow.start_run():
    mlflow.log_param("model_type", "LinearRegression")
    mlflow.log_param("maxIter", 20)
    mlflow.log_metric("rmse", rmse_2)