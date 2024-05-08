import pandas as pd
import regex as re

my2016 = pd.read_csv("2016.csv")
my2017 = pd.read_csv("2017.csv")
my2019 = pd.read_csv("2019.csv")
my2020 = pd.read_csv("2020.csv")
my2021 = pd.read_csv("2021.csv")

df = pd.concat([my2016,my2017,my2019,my2020,my2021])
listNames = []
for index, row in df.iterrows():
    combined_name = str(row["First name"]) + str(row["Last name"])
    combined_name = re.sub(r"\'", "", combined_name)
    combined_name = re.sub(r"\.", "", combined_name)
    combined_name_without_spaces = re.sub(r"\s+", "", combined_name)
    combined_name_without_spaces = combined_name_without_spaces.lower()
    listNames.append(combined_name_without_spaces)
    
df["clean_name"] = listNames



df.to_csv('combined.csv')