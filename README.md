# TEMPLATE-base-repo

## Cleaning and processing of data

The cleaning folder includes various scripts used to clean and process the data files. It includes the file 'ldw-convert7.py', which is based off of Prof. Langon's script to turn html documents to csv files. We have updated it to now include a "tolerance", which is described in detail in the paper's methodology. It also includes various scripts related to the spellchecking of the descriptions column. 

The data loss folder includes several scripts written to check for consistency in the data processing pipeline.

# original_csv

This folder includes the various processed CSV files

# EDA & Stats

This folder includes the notebooks used to generate descriptive statistics and visuals for the client and for the final paper. 

# NLP

In the NLP folder, the script 'negative.py' is the code used for basic sentiment analysis.

The 'NLP Modeling & SHAP.ipynb' includes the majority of the analysis related to the description of the complaint - here, we process the descriptions column, fit an NLP model, and validate that model.
In the file, we also compute SHAPley values and generate visualizations and statistics for the client and for the final paper. Refer to the methodology section of the paper for greater detail.

The folder also includes the final, combined, cleaned csv file used for analyses

# Officer Level

This folder contains all the scripts used to assist in our officer-level analysis. It is important to note that this analysis ran mostly in parallel of the other analyses, so there is a different README file in this folder that will explain the chronological ordering of the scripts with minor redundancies.
