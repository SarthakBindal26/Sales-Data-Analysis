import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt

#load the dataset
df = pd.read_csv("sales.csv", sep="\t")
print(df.columns)

#remove duplicate rows
df.drop_duplicates(inplace=True)

#remove rows with missing values
df.dropna(inplace=True)

#Convert data column to date time
df["Date"] = pd.to_datetime(df["Date"])

#Create total sales column
df["Total"] = df["Price"] * df["Quantity"]

print("\n==========SALES REPORT==========")

print("Total Revenue: ", df["Total"].sum())

print("\nAverage Sale: ", np.mean(df["Total"]))

print("Median Sale: ", np.median(df["Total"]))

print("Standard Deviation: ", np.std(df["Total"]))

print("Maximum Sale: ", np.max(df["Total"]))

print("Minimum Sale: ", np.min(df["Total"]))

#BEST SELLING PRODUCT!
best_product = df.groupby("Product")["Quantity"].sum().idxmax()
print("\nBest Selling Product: ", best_product)

#SALES BY CATEGORY!
print("\nSales By Category: ")
print(df.groupby("Category")["Total"].sum())

#SALES BY CITY!
print("\nSales By City: ")
print(df.groupby("City")["Total"].sum())

#MONTHLY SALES!
df["Month"] = df["Date"].dt.month_name()
monthly_sales = df.groupby("Month")["Total"].sum()

#Bar Chart!
product_sales = df.groupby("Product")["Total"].sum()
plt.figure(figsize=(8,5))
product_sales.plot(kind="bar")
plt.title("Sales By Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

#Pie Chart!
category_sales = df.groupby("Category")["Total"].sum()
plt.figure(figsize=(6,6))
category_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Category Share")
plt.ylabel("")
plt.show()

#Line Chart!
plt.figure(figsize=(8,5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()

#Histogram!
plt.figure(figsize=(8,5))
plt.hist(df["Total"], bins=5)
plt.title("Order Value Distribution")
plt.xlabel("Order Value")
plt.ylabel("Frequency")
plt.show()

#Scatter Plot!
plt.figure(figsize=(8,5))
plt.scatter(df["Price"],df["Quantity"])
plt.title("Price VS Quantity")
plt.xlabel("Price")
plt.ylabel("Quantity")
plt.show()