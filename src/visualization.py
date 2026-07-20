import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("../data/cleaned_superstore.csv")

# Group sales by category
sales = df.groupby("Category")["Sales"].sum()

# Create bar chart
plt.figure(figsize=(8, 5))
sales.plot(kind="bar")

plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# Make x-axis labels horizontal
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()