#17. Data Cleaning – Wrong Data
import pandas as pd

data = {
    "Name": ["Ale", "Bbe", "Chr","Boob", "Bob"],
    "Age": [25, 230, 35, 45, 50 ]   
}

df = pd.DataFrame(data)
print(df)
# Replace the wrong value with a correct one
df.loc[df["Age"] > 100, "Age"] = 30
print(df)

# Remove rows with wrong data
df = df[df["Age"] < 100]
print(df)
#Example: Replace a specific value

df["Name"] = df["Name"].replace("Ale", "AI")   # Fix a typo
print(df)
