#9.named index
import pandas as pd
st = {
    "Name": ["Ak", "Bh", "Ck","dk","ek"],
    "Score": [75, 60, 68,78,52]
}

f = pd.DataFrame(st, index=["S1", "S2", "S3","S4", "S5"])
print(f)
#Use set_index() on an existing DataFrame
f2 = f.set_index("Name")
print(f2)
