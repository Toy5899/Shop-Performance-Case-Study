# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC CREATING VISUALS USING MATPLOTLIB FOR OUR SHOP PERFORMANCE CASE STUDY

# COMMAND ----------

# importing the libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# loading my final dataset

final_df = pd.read_csv(
    "/Volumes/casestudy4/orders/cleaned_csv_files/final_shop_analysis.csv"
)

# Display the first five rows
display(final_df)


# COMMAND ----------

# MAGIC %md
# MAGIC CALCULATING THE THREE KPIS

# COMMAND ----------


# KPI 1: Calculate Actual Revenue
actual_revenue = final_df["ActualRevenue"].sum()

# KPI 2: Count completed and paid orders
total_orders = final_df[
    (final_df["Status"] == "Completed") &
    (final_df["PaymentStatus"] == "Paid")
]["OrderID"].nunique()

# KPI 3: Calculate Average Order Value
average_order_value = actual_revenue / total_orders

# Create a table to display our three KPIs
kpi_df = pd.DataFrame({
    "KPI": [
        "Actual Revenue",
        "Total Orders",
        "Average Order Value"
    ],
    "Value": [
        actual_revenue,
        total_orders,
        average_order_value
    ]
})

# Display the KPI table
display(kpi_df)


# COMMAND ----------

# MAGIC %md
# MAGIC CREATING OUR KPIS

# COMMAND ----------


# Create a figure with 3 KPI cards in one row
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

# Store the KPI titles and formatted values
kpi_titles = [
    "Actual Revenue",
    "Completed and Paid Orders",
    "Average Order Value"
]

kpi_values = [
    f"{actual_revenue:,.2f}",
    f"{total_orders:,}",
    f"{average_order_value:,.2f}"
]

# Create each KPI card
for ax, title, value in zip(axes, kpi_titles, kpi_values):

    # Set the background colour of each card
    ax.set_facecolor("#EAF2F8")

    # Display the KPI title
    ax.text(0.5, 0.65, title,
            ha="center", va="center",
            fontsize=13, fontweight="bold")

    # Display the KPI value
    ax.text(0.5, 0.40, value,
            ha="center", va="center",
            fontsize=22, fontweight="bold")

    # Remove the X and Y axes
    ax.set_xticks([])
    ax.set_yticks([])

    # Add borders around the cards
    for spine in ax.spines.values():
        spine.set_edgecolor("#B0C4DE")

# Add the dashboard title
fig.suptitle("Shop Performance Dashboard",
             fontsize=20, fontweight="bold")

# Adjust spacing
plt.tight_layout()

# Display the KPI cards
plt.show()


# COMMAND ----------

# MAGIC %md
# MAGIC MONTHLY REVENUE TREND- TO UNDERSTAND HOW THE SHOP'S REVENUE CHANGED FROMMONTH TO MONTH

# COMMAND ----------


# Convert OrderDate to a proper date format
final_df["OrderDate"] = pd.to_datetime(final_df["OrderDate"])

# Create a column containing the year and month
final_df["YearMonth"] = final_df["OrderDate"].dt.to_period("M").astype(str)

# Group transactions by month and calculate total actual revenue
monthly_revenue = (
    final_df.groupby("YearMonth")["ActualRevenue"]
    .sum()
    .reset_index()
    .sort_values("YearMonth")
)

# Display the monthly revenue table
display(monthly_revenue)


# COMMAND ----------


import matplotlib.pyplot as plt# Set the chart size

plt.figure(figsize=(12, 5))

# Create a line chart with circle markers
plt.plot(
    monthly_revenue["YearMonth"],
    monthly_revenue["ActualRevenue"],
    marker="o",
    linestyle="-",
    color="red",
    linewidth=2,
    markersize=5
)

# Add the chart title
plt.title("Monthly Actual Revenue Trend", fontsize=16, fontweight="bold")

# Add X-axis and Y-axis labels
plt.xlabel("Year and Month", fontsize=12)
plt.ylabel("Actual Revenue", fontsize=12)

# Rotate the month labels for better readability
plt.xticks(rotation=90)

# Add gridlines
plt.grid(True, linestyle="--", alpha=0.5)

# Adjust the chart layout
plt.tight_layout()

# Display the chart
plt.show()


# COMMAND ----------

# MAGIC %md
# MAGIC ACTUAL REVENUE BY PRODUCT CATEGORY - TO SEE WHICH PRODUCT CATEGORY GENERATES HIGH OR LOW REVENUE

# COMMAND ----------


# Group the data by product category
# Calculate total actual revenue for each category
category_revenue = (
    final_df.groupby("Category")["ActualRevenue"]
    .sum()
    .reset_index()
    .sort_values("ActualRevenue", ascending=False)
)

# Display the category revenue table
display(category_revenue)


# COMMAND ----------


# Set the chart size
plt.figure(figsize=(11, 6))

# Create a vertical bar chart
bars = plt.bar(
    category_revenue["Category"],
    category_revenue["ActualRevenue"],
    color="steelblue",
    width=0.6
)

# Add the chart title
plt.title("Actual Revenue by Product Category",
          fontsize=16, fontweight="bold")

# Add X-axis and Y-axis labels
plt.xlabel("Product Category", fontsize=12)
plt.ylabel("Actual Revenue", fontsize=12)

# Rotate category names for readability
plt.xticks(rotation=30, ha="right")

# Add horizontal gridlines
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Add revenue values above each bar
plt.bar_label(bars, fmt="%.0f", padding=3)

# Adjust spacing
plt.tight_layout()

# Display the chart
plt.show()


# COMMAND ----------

# MAGIC %md
# MAGIC Top 10 Best-Selling Products- identify the 10 products that sold the highest number of units.

# COMMAND ----------


# Select completed and paid orders
successful_orders = final_df[
    (final_df["Status"] == "Completed") &
    (final_df["PaymentStatus"] == "Paid")
]

# Group products and calculate total quantity sold
top_products = (
    successful_orders.groupby("ProductName")["Quantity"]
    .sum()
    .reset_index()
    .sort_values("Quantity", ascending=False)
    .head(10)
)

# Display the top 10 products
display(top_products)


# COMMAND ----------


# Set the chart size
plt.figure(figsize=(12, 6))

# Create a horizontal bar chart
bars = plt.barh(
    top_products["ProductName"],
    top_products["Quantity"],
    color="steelblue"
)

# Add the chart title
plt.title("Top 10 Best-Selling Products",
          fontsize=16, fontweight="bold")

# Add X-axis and Y-axis labels
plt.xlabel("Quantity Sold", fontsize=12)
plt.ylabel("Product Name", fontsize=12)

# Display the highest-selling product at the top
plt.gca().invert_yaxis()

# Add vertical gridlines
plt.grid(axis="x", linestyle="--", alpha=0.5)

# Add quantity labels at the end of each bar
plt.bar_label(bars, fmt="%.0f", padding=3)

# Add extra space for the labels
plt.xlim(0, top_products["Quantity"].max() * 1.15)

# we use this code to adjust the space
plt.tight_layout() 

# Display the chart
plt.show()


# COMMAND ----------

# MAGIC %md
# MAGIC ActualRevenue by city -To identify which cities generate the highest actual revenue for our shop.

# COMMAND ----------


# Group the data by city and calculate actual revenue
city_revenue = (
    final_df.groupby("City")["ActualRevenue"] # groups transactions to city
    .sum() # calculatestotal actual revenue foreach city
    .reset_index() # converts the grouped results in toa data frame
    .sort_values("ActualRevenue", ascending=False)
    .head(10)
)

# Display the top 10 cities
display(city_revenue)


# COMMAND ----------


# Set the chart size
plt.figure(figsize=(12, 6))

# Create a vertical bar chart
bars = plt.bar(
    city_revenue["City"],
    city_revenue["ActualRevenue"],
    color="teal",
    width=0.6
)

# Add the chart title
plt.title("Top 10 Cities by Actual Revenue",
          fontsize=16, fontweight="bold")

# Add X-axis and Y-axis labels
plt.xlabel("City", fontsize=12)
plt.ylabel("Actual Revenue", fontsize=12)

# Rotate city names for readability
plt.xticks(rotation=45, ha="right")

# Add horizontal gridlines
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Add revenue values above each bar
plt.bar_label(bars, fmt="%.0f", padding=3)

# Add extra space above the bars
plt.ylim(0, city_revenue["ActualRevenue"].max() * 1.15)

# Adjust chart spacing
plt.tight_layout()

# Display the chart
plt.show()


# COMMAND ----------

# MAGIC %md
# MAGIC Order Status Distribution- To understand how orders are distributed across different statuses: Completed, Cancelled, and Returned.

# COMMAND ----------


# Count the number of unique orders for each status
order_status = (
    final_df.groupby("Status")["OrderID"]
    .nunique()
    .reset_index()
)
order_status = order_status.withColumnRenamed("OrderID", "TotalOrders")

# Display the order status table
display(order_status)

# COMMAND ----------


# Set the chart size
plt.figure(figsize=(8, 6))

# Create the pie chart
plt.pie(
    order_status["TotalOrders"],
    labels=order_status["Status"],
    autopct="%1.1f%%",
    startangle=90,
    colors=["steelblue", "orange", "lightgreen"]
)

# Add the chart title
plt.title("Order Status Distribution",
          fontsize=16, fontweight="bold")

# Keep the pie chart circular
plt.axis("equal")

# Display the chart
plt.show()


# COMMAND ----------

# MAGIC %md
# MAGIC Actual Revenue by Customer Segment -To identify which customer segments contribute the most actual revenue to our shop.

# COMMAND ----------


# Group the data by customer segment
# Calculate total actual revenue for each segment
segment_revenue = (
    final_df.groupby("CustomerSegment")["ActualRevenue"]
    .sum()
    .reset_index()
    .sort_values("ActualRevenue", ascending=False)
)

# Display the customer segment revenue table
display(segment_revenue)


# COMMAND ----------


# Set the chart size
plt.figure(figsize=(10, 6))

# Create a vertical bar chart
bars = plt.bar(
    segment_revenue["CustomerSegment"],
    segment_revenue["ActualRevenue"],
    color="mediumpurple",
    width=0.6
)

# Add the chart title
plt.title("Actual Revenue by Customer Segment",
          fontsize=16, fontweight="bold")

# Add X-axis and Y-axis labels
plt.xlabel("Customer Segment", fontsize=12)
plt.ylabel("Actual Revenue", fontsize=12)

# Rotate labels for readability
plt.xticks(rotation=30, ha="right")

# Add horizontal gridlines
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Display revenue values above the bars
plt.bar_label(bars, fmt="%.0f", padding=3)

# Add extra space above the bars
plt.ylim(0, segment_revenue["ActualRevenue"].max() * 1.15)

# Adjust chart spacing
plt.tight_layout()

# Display the chart
plt.show()
