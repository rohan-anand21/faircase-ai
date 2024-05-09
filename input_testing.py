import pandas as pd
import os

golden_record = {"combined_dataset_w_clean_names_after_spellcheck.csv": 2195,
                 "combined.csv": 2195,
                 "peopleAllegations.csv": 892, # this number is after unknown officers have been removed
                 "binsPeopleAllegations.csv": 892,
                 "2016.csv": 518,
                 "2017.csv": 535,
                 "2019.csv": 588,
                 "2020.csv": 446,
                 "2021.csv": 108,
                 }


for i in golden_record.keys():
    if os.path.exists(i): 
        df = pd.read_csv(i)
        if len(df) == golden_record[i]:
            print("Test passed for " + i + ".")
        else:
            print("Test failed for " + i + ".")