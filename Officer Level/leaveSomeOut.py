import pandas as pd
import numpy as np
import math

df = pd.read_csv("binsPeopleAllegations.csv")
df = df.select_dtypes(include='number')
df['total'] = df.iloc[:,:].sum(axis=1)

total_allegations = df['total'].sum()
print(df)
print(total_allegations)

sorted_df = df.sort_values(by='total',ascending=False)
print(sorted_df)

first_5 = sorted_df['total'].head(5)

print(first_5.sum())
offPropArray = []
allPropArray = []

percentages = []
for i in range(0,101):
    percentages.append(i)

for i in percentages:
    prop = i / 100
    num_off = len(sorted_df)
    first_n = math.ceil(prop * num_off)
    first_n_allegations = sorted_df['total'].head(first_n).sum()
    print("The first " + str(first_n) + " officers with the most allegations account for " + str(first_n_allegations) + " allegations.")
    print("That means " + str(round((first_n / num_off) * 100,2)) + '%' + ' of officers account for ' + str(round(first_n_allegations/total_allegations * 100,2)) + '%' + ' of all allegations.')
    print(" -------------- ")
    offProp = round((first_n / num_off) * 100,2)
    allProp = round(first_n_allegations/total_allegations * 100,2)
    offPropArray.append(offProp)
    allPropArray.append(allProp)
print(total_allegations)
df2 = pd.DataFrame({'Percentage of Officers': offPropArray, 'Percentage of Total Allegations': allPropArray})
df2.to_csv("Percent of Officer Statistics.csv",index=False)