#6.Dataframe
import pandas as pd

AVENGERS = {
    "Name": ["CAPTAIN AMERICA", "IRON MAN","THOR"],
    "Age": [25, 30, 35],
    "City": ["Chennai", "Mumbai", "Delhi"]
}

d = pd.DataFrame(AVENGERS)
print(d)
