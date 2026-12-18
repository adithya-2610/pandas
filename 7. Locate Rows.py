#7.Locate Rows
import pandas as pd

st = {
    "Name": ["Adithya Kiran", "Basker","Charulatha"],
    "Age": [25, 40, 45]
}
df = pd.DataFrame(st)

print(df.loc[1])
print(df.iloc[2])
