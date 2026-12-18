#load data using string
import pandas as pd

df = pd.read_csv("marks.csv")
print(df.to_string())
