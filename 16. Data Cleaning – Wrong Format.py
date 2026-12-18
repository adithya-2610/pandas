#Data cleaning -wrong format
import pandas as pd
data = {
    "Name": ["Ak", "Bb"],
    "JoinDate": ["2026/02/15", "2012/06/20"]
}

df = pd.DataFrame(data)
print(df)
# Convert string to proper datetime format
df["JoinDate"] = pd.to_datetime(df["JoinDate"])
print(df)
print(df.dtypes)
 
