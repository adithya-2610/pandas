#18. correlation
import pandas as pd
data = {
    "Hrs_Sty": [10, 20, 13, 24, 15],
    "Exm_Sr":    [90, 95, 55, 62, 35],
    "Sl_Hrs":   [5, 6, 3, 4, 8]
}
df = pd.DataFrame(data)
print(df.corr())
