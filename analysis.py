import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
data = pd.read_csv("data.csv")
print("✅ Data Loaded:")
print(data.head())

# Clean data
cleaned = data.dropna()
print("\n✅ After Cleaning:")
print(cleaned.head())

# Basic statistics
print("\n📊 Basic Statistics:")
print("Mean:", cleaned["value"].mean())
print("Median:", cleaned["value"].median())
print("Maximum:", cleaned["value"].max())
print("Minimum:", cleaned["value"].min())

# Bar chart
plt.figure(figsize=(8,4))
plt.bar(cleaned["name"], cleaned["value"], color="skyblue")
plt.title("Values by Name")
plt.xlabel("Name")
plt.ylabel("Value")
plt.tight_layout()
plt.show()
