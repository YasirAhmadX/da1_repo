import pandas as pd

# Load your dataset
df = pd.read_csv("your_data.csv")

# Preview the data
print("Initial shape:", df.shape)
print("Missing values:\n", df.isnull().sum())

# Drop duplicate rows
df = df.drop_duplicates()

# Fill missing values (example: fill numeric columns with mean)
numeric_cols = df.select_dtypes(include='number').columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

# Standardize column names: lowercase and replace spaces with underscores
df.columns = df.columns.str.lower().str.replace(' ', '_')

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("Cleaned shape:", df.shape)
