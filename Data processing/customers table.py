# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///
# MAGIC %md
# MAGIC importing pandas
# MAGIC

# COMMAND ----------

import pandas as pd
import numpy as np

# COMMAND ----------

customers=spark.table("casestudy4.customers.customers")
customers=customers.toPandas()
display(customers)

# COMMAND ----------

#CHECKING HOW MY TABLE LOOKS LIKE

df =spark.read.table("casestudy4.customers.customers")
display(df)

# COMMAND ----------

#CHECKING THE NUMBER OF ROWS AND COLUMNS
customers.shape

# COMMAND ----------

#CHECKING THE COLUMNS
customers.columns

# COMMAND ----------

#CHECKING FOR NULL VALUES
customers.isnull().sum()

# COMMAND ----------

#CHECKING FOR DUPLICATES IN CUSTOMER ID
customers['CustomerID'].duplicated().sum()

# COMMAND ----------


#CHECKING FOR DUPLICATES
customers.duplicated().sum()

# COMMAND ----------

#CHECKING THE DATATYPES
customers.dtypes

# COMMAND ----------

# checking for customer segment
customers['CustomerSegment'].value_counts()

# COMMAND ----------

#checking how many customers in each city # CHECKING THE DISTINCT VALUE IN A COLUMN AND HOW MANY TIMES IT APPERS
customers['City'].value_counts()

# COMMAND ----------

customers['Age'].describe()

# COMMAND ----------

customers[customers['Age'].isnull()]

# COMMAND ----------

customers[customers['City'].isnull()]

# COMMAND ----------

customers['Age'].describe()

# COMMAND ----------

#FIND THE MEDIAN AGE AND USE IT TO REPLACE MISSING AGES
customers['Age'] = customers['Age'].fillna(customers['Age'].median())

# COMMAND ----------


customers['Age'].isnull().sum()

# COMMAND ----------

customers['Age'].describe()

# COMMAND ----------

#REPLACING THE MISSING VALUES WITH UNKNOWN
customers['City'] = customers['City'].fillna('Unknown')

# COMMAND ----------

customers['City'].isnull().sum()

# COMMAND ----------

customers['City'].value_counts()

# COMMAND ----------

#importing pandas
import pandas as pd   

# Convert the SignupDate column to a proper date format
customers["SignupDate"] = pd.to_datetime(
    customers["SignupDate"],
    errors="coerce"
)

# Check the data type of SignupDate
customers["SignupDate"].dtype

# COMMAND ----------

# Check if there are any missing values after converting SignupDate
customers["SignupDate"].isnull().sum()

# COMMAND ----------

# Save the cleaned Customers DataFrame as a Databricks table
# This allows us to use the cleaned data in another notebook
spark.createDataFrame(customers).write.mode("overwrite").saveAsTable("casestudy4.customers.cleaned_customers")

# COMMAND ----------

# Save the cleaned Customers DataFrame as a CSV file
# index=False prevents Pandas from adding an extra index column
customers.to_csv("/Volumes/casestudy4/customers/cleaned_csv_files/cleaned_customers.csv", index=False)

# Confirm that the cleaned file was saved
print("Cleaned Customers table saved successfully.")

# COMMAND ----------

display(spark.table("casestudy4.customers.cleaned_customers"))