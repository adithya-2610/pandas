#15. Data Cleaning – Empty Cells
import pandas as pd

df = pd.read_csv("marks.csv")
print(df.isnull())        
print(df.isnull().sum())

#Option 1: Remove rows with empty cells

df_clean = df.dropna()
print(df_clean)
#Option 2: Fill empty cells with a value

df_filled = df.fillna(0)
print(df_filled)
# Replace NaN with 0
df_filled = df.fillna("Unknown")
print(df_filled)
# Replace NaN with a string
df_filled = df["Age"].fillna(df["Age"].mean())
print(df_filled)

