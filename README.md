# Boston Police Department Complaint Analysis
In this project, we were given a dataset containing complaint data against the Boston Police Department from many of the last few years. We took these PDFs, converted them to CSVs, combined them, and then performed a variety of analyses to identify patterns of excessive force and/or identity-based descrimination, if they exist in these data. We performed two main analyses: officer-level and complaint language. In the former, we converted the data to aggregate allegation data on each unique officer represented in the original dataset and then performed mostly statistical analysis. In the latter, the words associated with each complaint were analysed using various NLP approaches. The findings along with more detailed methodology and issue background can be found [here](https://docs.google.com/document/d/19xuPvtpTnPNftAT1D4t8FKbYf282qE3XivXAKO83bsQ/edit?usp=sharing).

## Starting Out

As mentioned in the Officer Level header, that analysis ran in parallel and thus has a separate README that will walk through the chronology to generate its relevant files.

Otherwise, please download the "combined_dataset_w_clean_names_after_spellcheck.csv" file in the NLP folder first. After that, open the "cleaning" folder and run "final_cleaning to specll check.py" to run automated spell checking. The "misspell.py" is not necessary, it just outputs a text file dictionary used for replacements that is hardcoded in the previous file. Follow the "Allegations.ipynb" to generate a new file that combines all allegations into one of five unique categories. In the NLP folder, "negative.py" runs basic sentiment analysis on the description column. After these, every other important file is a Python notebook with built-in chronology. These can be run in any order after cleaning is done! The data loss files are not in a notebook but are self-explanatory and optional for the analyses to run.

Important: Outside of the Officer Level files which are completley self-contained and already have correct input file names, the rest of the analyses will use the cleaned, combined dataset (the length 2195 one) for their inputs. You may need to change the input file path name depending on which file you have, "combined.csv" (from Officer Level) or "combined_dataset_w_clean_names_after_spellcheck" (from NLP, used in the rest). Change it to one of those with the correct path.

## Cleaning and processing of data

The cleaning folder includes various scripts used to clean and process the data files. It includes the file 'ldw-convert7.py', which is based off of Prof. Langon's script to turn html documents to csv files. We have updated it to now include a "tolerance", which is described in detail in the paper's methodology. It also includes various scripts related to the spellchecking of the descriptions column. 

The data loss folder includes several scripts written to check for consistency in the data processing pipeline.

## Testing and Coverage

Most of the analyses did not rely on multiple people changing the same files after the original combining and cleaning of the datasets was done. Thus, there is one test included as a file in the parent directory: "input_testing.py". This will check every input file that has been used across the analyses and check its length to ensure that it is the most up-to-date version. Records were often deleted during cleaning which is why this is an effective test.

## original_csv

This folder includes the various processed CSV files.

## EDA & Stats

This folder includes the notebooks used to generate descriptive statistics and visuals for the client and for the final paper. 

## NLP

In the NLP folder, the script 'negative.py' is the code used for basic sentiment analysis.

The 'NLP Modeling & SHAP.ipynb' includes the majority of the analysis related to the description of the complaint - here, we process the descriptions column, fit an NLP model, and validate that model.
In the file, we also compute SHAPley values and generate visualizations and statistics for the client and for the final paper. Refer to the methodology section of the paper for greater detail.

The folder also includes the final, combined, cleaned csv file used for analyses

## Officer Level

This folder contains all the scripts used to assist in our officer-level analysis. It is important to note that this analysis ran mostly in parallel of the other analyses, so there is a different README file in this folder that will explain the chronological ordering of the scripts with minor redundancies.

# All Fall '24 work has been done in the fa24 directory, please find the readme in that folder.