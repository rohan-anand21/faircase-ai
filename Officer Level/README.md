This README will direct you through the proper chronological ordering of the officer level scripts. First, we are assuming that you have five PDF files: “2016.csv”, “2017.csv”, “2019.csv”, “2020.csv”, and “2021.csv”. These were the outputs of the manual pixel parameter tuning on Langon’s PDF to CSV conversion script. Most if not all of these scripts use the “pandas” library, so this will not be addressed. Those five files can be found in the "original_csv" folder.

# combining.py

This file combines the five aforementioned PDF files into one CSV file, “combined.csv”. Aside from just combining, it also creates a new column “clean_name” which combines the “First name” and “Last name” columns, makes them all lowercase, and removes all spaces using regex.

# makePeopleAllegations.py

This file takes the “combined.csv” file as an input and outputs a file called “peopleAllegations.csv”, the latter of which is formatted such that every row is a unique officer (determined by the “clean_name” column) and the columns are allegation types. The cells are the total number of that specific allegation type that an officer has racked up across the entire dataset.

# fixingCounts.py

You’ll notice that in “peopleAllegations.csv”, there are certain allegation columns that are listed like “[Allegation] (x counts)”. Due to our approach of combining allegations according to their names, that was not combined with “[Allegation]”. Not only do we need to combine these columns, but we need to make sure that the number of counts persists during the combination. This was accomplished using regex to find columns that match the above format and then multiplying x by every value of the columns before merging with its similarly named column. 

Furthermore, there were three unknown name officer rows: “nannan”, “nanunknown”, and “nanunknowncivilian”. These rows were dropped for officer-level analysis, but can be (and was) commented out for broader analysis that does not depend on who the officer is. This file takes the “peopleAllegations.csv” as an input and outputs a file of the same name that overwrites it.

allegationStatistics.py

This file was mostly used for exploratory data analysis. It takes “peopleAllegations.csv” as an input, sums each column to get the total number of each allegation type, and then sorts them in descending order and graphs. This was for us to see if a few allegations were highly representative of the total number of allegations, which was true. You can also change the “percent_input” variable to a number between 0 and 1 to see how the top x percent allegations account for the total number of allegations.

# makeBinsPeopleAllegations.py

This file takes “peopleAllegations.csv” as an input and outputs “binsPeopleAllegations.csv”. Even after previous attempts to combine misspelled allegations and allegations with counts in the name, there were still so many unique allegations. Thus, we worked with our client to map every single allegation to one of five bins. This script outputs a file in which every row is still a unique officer, but every column (aside from the officer’s name) is one of the five bins, and each cell is the aggregate number of allegations they have against them that fall into each category.

# clustering.py

This file was used to see if there were clusters of allegations applied at an officer level. It takes the “binsPeopleAllegations.csv” as input and shows the elbow graph. The “scaler” variable can be changed from MinMaxScaler() to QuantileTransformer(), but both showed inconclusive evidence of clustering.

# leaveSomeOut.py

This file works very similarly to allegationStatistics.py in that it is interested in taking some percentage of the most impactful inputs and determining how much of the outputs they account for. In this context, it is using individual officers as the input instead of allegation categories. First, a new column “total” is created where each value is the sum of every other value in that row for all numeric columns. This is the total number of allegations against the officer in that row. Then, that dataset is ordered in descending order of that column. There is a percentages array that currently is populated with every whole number value between 0 and 100, but you can change it to be whatever percentages of the input you are interested in. For each value in this array, the program calculates the total number of allegations that the value’s percentage of top officers accounts for. Finally, these pairs are exported into “Percent of Officer Statistics.csv” so that they can be visualized.

# correlationMatrix.R
	
This file is the only non-Python file used in the officer-level analysis. It takes the “binsPeopleAllegations.csv” file as input and produces a correlation matrix. The correlation measure can be changed by the “method” parameter. We used “kendall” and “pearson”. 



