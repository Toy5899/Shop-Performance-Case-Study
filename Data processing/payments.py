# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///

import pandas as pd
import numpy as np

# COMMAND ----------

payments=spark.table("casestudy4.payments.payments")
payments=payments.toPandas()
display(payments)

# COMMAND ----------

df =spark.read.table("casestudy4.customers.customers")
display(df)

# COMMAND ----------

# Check the number of rows and columns in the Payments table
payments.shape

# COMMAND ----------

payments.info()

# COMMAND ----------

payments.head()

# COMMAND ----------

payments.tail()

# COMMAND ----------

# Checking for missing values in every column of the Payments table
payments.isnull().sum()

# COMMAND ----------

# Removing rows where PaymentDate is missing
payments = payments.dropna(subset=["PaymentDate"]).copy()

# Checking that there are no missing PaymentDate values remaining
payments["PaymentDate"].isnull().sum()

# COMMAND ----------

# Checking for completely duplicated rows in the Payments table
payments.duplicated().sum()

# COMMAND ----------

# Checking whether any PaymentID appears more than once
payments["PaymentID"].duplicated().sum()

# COMMAND ----------

# Display all PaymentStatus values and their counts
# This helps us check for inconsistent spelling or unexpected statuses
payments["PaymentStatus"].value_counts(dropna=False)

# COMMAND ----------

# Converting PaymentDate to a proper datetime format
# This allows us to work with payment dates correctly later
payments["PaymentDate"] = pd.to_datetime(
    payments["PaymentDate"],
    errors="coerce"
)

# after conversion checked the datatype
payments["PaymentDate"].dtype

# COMMAND ----------

# Checking whether there are any missing PaymentDate values
# after converting the column to datetime
payments["PaymentDate"].isnull().sum()

# COMMAND ----------

# Checking the earliest and latest payment dates
# This helps us understand the period covered by the Payments table
payments["PaymentDate"].agg(["min", "max"])

# COMMAND ----------

# Checking all columns for any remaining missing values
# This confirms that the Payments table is fully cleaned
payments.isnull().sum()

# COMMAND ----------

# checking the final number of rows and columns
# after cleaning the Payments table
payments.shape

# COMMAND ----------

# Saving the cleaned Payments DataFrame as a CSV file
# index=False prevents an extra index column from being saved
payments.to_csv("/Volumes/casestudy4/payments/cleaned_csv_files/cleaned_payments.csv", index=False)

# Confirm that the cleaned Payments table was saved successfully
print("Cleaned Payments table saved successfully.")

# COMMAND ----------

# converting the cleaned Pandas Payments DataFrame to a Spark DataFrame
payments_spark = spark.createDataFrame(payments)

# Saving the cleaned Payments data as a Databricks table
payments_spark.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable("casestudy4.payments.cleaned_payments")

# Confirming that the table was saved successfully
print("Cleaned Payments table saved successfully.")


# COMMAND ----------

# wanted to check the cleaned table
display(spark.table("casestudy4.payments.cleaned_payments"))