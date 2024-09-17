import pandas as pd
import numpy as np
import regex as re
import csv



allegation_count = {}
# open csv and iterate through its rows
with open('combined.csv', mode='r',encoding="utf8") as file:
    csv_reader = csv.DictReader(file)
    for row in csv_reader:
        person = row['clean_name']
        allegation = row['Allegation']
        if person in allegation_count:
            if allegation in allegation_count[person]:
                allegation_count[person][allegation] += 1
            else:
                allegation_count[person][allegation] = 1
        else:
            allegation_count[person] = {allegation: 1}
data = [{'Person': person, **allegations} for person, allegations in allegation_count.items()]



df = pd.DataFrame(data)
integer_columns = df.select_dtypes(include='number').columns
df[integer_columns] = df[integer_columns].fillna(0) # fill blanks with 0's

df.to_csv('peopleAllegations.csv', index=False)
