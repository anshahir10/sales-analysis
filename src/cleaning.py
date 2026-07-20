import pandas as pd

# Load dataset
df = pd.read_csv("../data/superstore.csv", encoding="latin1")

print("Original Shape:", df.shape)

# Remove duplicate rows
df = df.drop_duplicates()

print("New Shape:", df.shape)

# Save cleaned dataset
df.to_csv("../data/cleaned_superstore.csv", index=False)

print("✅ Data cleaned successfully!")