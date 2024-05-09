## Boston Police Department Complaint Analysis
In this project, we were given a dataset containing complaint data against the Boston Police Department from many of the last few years. We took these PDFs, converted them to CSVs, combined them, and then performed a variety of analyses to identify patterns of excessive force and/or identity-based descrimination, if they exist in these data. We performed two main analyses: officer-level and complaint language. In the former, we converted the data to aggregate allegation data on each unique officer represented in the original dataset and then performed mostly statistical analysis. In the latter, the words associated with each complaint were analysed using various NLP approaches. The findings along with more detailed methodology and issue background can be found [here]([url](https://docs.google.com/document/d/19xuPvtpTnPNftAT1D4t8FKbYf282qE3XivXAKO83bsQ/edit?usp=sharing)).

# Cleaning and processing of data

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
