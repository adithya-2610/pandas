#8. Locate Multiple Rows
import pandas as pd

data = {
    "Name": ["Adi", "Arun", "Anitha", "Anjali"],
    "Age": [25, 40, 45, 88]
}
df = pd.DataFrame(data)

print(df.loc[[0, 2]])
print(df.iloc[1:2])   
