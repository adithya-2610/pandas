#18. Data Cleaning – duplicates
#Detect duplicate rows:

import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Alice", "Charlie"],
    "Age": [25, 30, 25, 35]
}

df = pd.DataFrame(data)
print(df.duplicated())

#Remove duplicate rows:

df_clean = df.drop_duplicates()
print(df_clean)

#Remove duplicates based on a specific column:

df_clean = df.drop_duplicates(subset=["Name"])
print(df_clean)
#Keep the last occurrence instead of first:

df_clean = df.drop_duplicates(keep="last")
print(df_clean)
