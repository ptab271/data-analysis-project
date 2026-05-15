
import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv("expenses.csv")

print("\n==== DATA PREVIEW ====\n")
print(df)

print("\n==== TOTAL SPENDING ====\n")
print(df["Amount"].sum())

print("\n==== BY CATEGORY ====\n")
category_sum = df.groupby("Category")["Amount"].sum()
print(category_sum)

# Plot
category_sum.plot(kind="bar", title="Spending by Category")
plt.show()

input("\nPress Enter to exit...")
