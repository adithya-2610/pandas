#13.Analyzing the Data – Head, Tail & Info Method
#head
import pandas as pd
df = pd.read_csv("marks.csv")
print(df.head())       
print(df.head(1))      
#tail
import pandas as pd
print(df.tail())       
print(df.tail(2)) 
#info
print(df.info())
