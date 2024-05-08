import pandas as pd
import numpy as np
import re

df = pd.read_csv("peopleAllegations.csv")
print(len(df.columns))
# Identify columns with similar names
similar_columns = {}
for col in df.columns:
    base_name = re.sub(r'\s+\(\d+.*', '', col)
    print("CLEANED: " + base_name)
    count_match = re.search(r'\((\d+)', col)
    count_multiplier = int(count_match.group(1)) if count_match else 1
    print("UNCLEANED: " + col)
    print(count_multiplier)

    if base_name not in similar_columns:
        similar_columns[base_name] = df[col].to_numpy() * count_multiplier
    else:
        similar_columns[base_name] = similar_columns[base_name] + (df[col].to_numpy() * count_multiplier)

fixed = pd.DataFrame.from_dict(similar_columns)

# be sure to drop unknown officers for officer-level analysis
# comment out if officer doesn't matter
missing = ["nannan","nanunknown","nanunknowncivilian"]
fixed = fixed[~fixed["Person"].isin(missing)]


fixed.to_csv("peopleAllegations.csv", index=False)




