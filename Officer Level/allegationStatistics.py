import pandas as pd
df = pd.read_csv("peopleAllegations.csv")

sums = df.select_dtypes(include='number').sum(axis=0)
sorted_sums = sums.sort_values(ascending=False)
print(sorted_sums)
total_sum = sums.sum()
print(total_sum)

import matplotlib.pyplot as plt
sorted_sums.plot(kind='bar', color='skyblue')
plt.xlabel('Column')
plt.ylabel('Sum')
plt.title('Sum of Numeric Columns')
plt.xticks(rotation=0)
plt.show()

#what percentage of most represented allegations account for what perecentage of total allegations
import math
percent_input = 0.1
print(str((math.floor(percent_input * len(sorted_sums)))/len(sorted_sums) * 100) + " percent of the inputs contains " + str(sorted_sums[:math.floor(percent_input * len(sorted_sums))].sum()/total_sum * 100) + " percent of the outputs.")
for label, value in sorted_sums[:(math.floor(percent_input * len(sorted_sums)))].iteritems():
    print(f"Allegation: {label}, Sum: {value}")