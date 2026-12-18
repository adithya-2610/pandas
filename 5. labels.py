#5 custom labels
import pandas as pd

scores = [50, 59, 57]
s = pd.Series(scores, index=["Al", "Bb", "Cre"])
print(s)
#5.Accessing a value by label:Dataframe
import pandas as pd
print(s["Bb"])   


