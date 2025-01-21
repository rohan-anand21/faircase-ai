***Project Information*** 

* What is the project name?  
  * NLG MA IA Complaints
* What is the link to your project’s GitHub repository?   
  * https://github.com/BU-Spark/ml-nlgma-ia-complaints/tree/dev
* What is the link to your project’s Google Drive folder? \*\**This should be a Spark\! Owned Google Drive folder \- please contact your PM if you do not have access\*\**  
  * https://drive.google.com/drive/u/0/folders/1rUybf10ZkCkT7l-UxGKxIZO3IQzRxiLz
* In your own words, what is this project about? What is the goal of this project?   
  * This project is about looking at allegations for BPD officers and then doing data visualization to find patterns and creating a model to assess cases and provide reasoning to predict the punishment for each sustained allegation. The goal is to visualize and describe patterns in the data and understand the reasoning behind the punishment of officers based on the rules they have violated.
* Who is the client for the project?  
  * Massachusetts Chapter of the National Lawyers Guild. 
* Who are the client contacts for the project?  
  * Lisa Gordon: GordonResearchConsulting@gmail.com
* What class was this project part of?  
  * DS549

***Dataset Information***

* What data sets did you use in your project? Please provide a link to the data sets, this could be a link to a folder in your GitHub Repo, Spark\! owned Google Drive Folder for this project, or a path on the SCC, etc.  
  * https://github.com/BU-Spark/ml-nlgma-ia-complaints/tree/dev/fa24/LLM_Assesment_Model/raw_db_data
  * https://github.com/BU-Spark/ml-nlgma-ia-complaints/tree/dev/fa24/EDA/data 
* Please provide a link to any data dictionaries for the datasets in this project. If one does not exist, please create a data dictionary for the datasets used in this project. **(Example of data dictionary)**   
* What keywords or tags would you attach to the data set?  
  * Domain(s) of Application: RAG LLM, NLP, Topic Modeling, Sentiment Analysis, Text Classification, Summarization, Anomaly Detection 
    * NLP  
    * Summarization  
  * Sustainability, Health, Civic Tech, Voting, Housing, Policing, Budget, Education, Transportation, etc.   
    * Policing

*The following questions pertain to the datasets you used in your project.*   
*Motivation* 

* For what purpose was the dataset created? Was there a specific task in mind? Was there a specific gap that needed to be filled? Please provide a description.   
  * We inherited data from the previous semester. It is a concatenation of officer allegations from 2016-2017, 2019-2020. 

*Composition*

* What do the instances that comprise the dataset represent (e.g., documents, photos, people, countries)? Are there multiple types of instances (e.g., movies, users, and ratings; people and interactions between them; nodes and edges)? What is the format of the instances (e.g., image data, text data, tabular data, audio data, video data, time series, graph data, geospatial data, multimodal (please specify), etc.)? Please provide a description.   
  * The instances (rows) represent Officer Allegations.  
  * There is only one type of instance.  
  * Tabular data.  
* How many instances are there in total (of each type, if appropriate)?  
  * There are 2169 instances.  
* Does the dataset contain all possible instances or is it a sample (not necessarily random) of instances from a larger set? If the dataset is a sample, then what is the larger set? Is the sample representative of the larger set? If so, please describe how this representativeness was validated/verified. If it is not representative of the larger set, please describe why not (e.g., to cover a more diverse range of instances, because instances were withheld or unavailable).  
  * The dataset is a sample as it only contains years 2016-2017, 2019-2020. The larger dataset is contained in a PDF that we were unable to convert to tabular data. I would say that our dataset is not representative because instances were not able to be extracted.  
* What data does each instance represent? “Raw” data (e.g., unprocessed text or images) or features? In either case, please provide a description.   
  * Columns include: 'IA No', 'Incident type', 'Received date', 'Title/rank (snap)', 'First name', 'Last name', 'Allegation', 'Finding', 'Action taken', 'Action taken date', 'Days or hours suspended', 'Disposition', 'Priority', 'Occurred date', 'Description', 'clean_name'  
* Is there any information missing from individual instances? If so, please provide a description, explaining why this information is missing (e.g., because it was unavailable). This does not include intentionally removed information, but might include redacted text.   
  * Yes, there are NAs in some columns and missing descriptions. Data is based on user input, so if the user doesn't fill in all the fields, the data is not available.
* Are there recommended data splits (e.g., training, development/validation, testing)? If so, please provide a description of these splits, explaining the rationale behind them  
  * No traditional data splits.   
* Are there any errors, sources of noise, or redundancies in the dataset? If so, please provide a description.   
  * None.  
* Is the dataset self-contained, or does it link to or otherwise rely on external resources (e.g., websites, tweets, other datasets)? If it links to or relies on external resources,   
  * Data is self-contained.
  * Are there guarantees that they will exist, and remain constant, over time;  
    * Yes, they are historical records.
  * Are there official archival versions of the complete dataset (i.e., including the external resources as they existed at the time the dataset was created)?  
    * Yes, in this PDF: https://drive.google.com/drive/u/0/folders/1DJQOvZElgyR01cb_-ueYFSdkojvCWm5J
  * Are there any restrictions (e.g., licenses, fees) associated with any of the external resources that might apply to a dataset consumer? Please provide descriptions of all external resources and any restrictions associated with them, as well as links or other access points as appropriate.   
    * No restrictions.  
* Does the dataset contain data that might be considered confidential (e.g., data that is protected by legal privilege or by doctor-patient confidentiality, data that includes the content of individuals’ non-public communications)? If so, please provide a description.   
  * No, all the data is publicly available.
* Does the dataset contain data that, if viewed directly, might be offensive, insulting, threatening, or might otherwise cause anxiety? If so, please describe why.   
  * No.
* Is it possible to identify individuals (i.e., one or more natural persons), either directly or indirectly (i.e., in combination with other data) from the dataset? If so, please describe how.   
  * Yes, contains first name and last name of officers.
* Dataset Snapshot, if there are multiple datasets please include multiple tables for each dataset. 

*COMPLAINTS CONVERTED - 2016,17,19,20_corrected_file_final-Spark-spring2024*

| Size of dataset | 2.3 MB |
| :---- | :---- |
| Number of instances | 2169 |
| Number of fields  | 16 |
| Labeled classes (for classification tasks) | N/A |
| Number of labels (for classification tasks) | N/A |

*Michelle Wu City Councilor 2010 to 2020 Allegations.xlsx*

| Size of dataset | 183 KB |
| :---- | :---- |
| Number of instances | 4176 |
| Number of fields  | 9 |
| Labeled classes (for classification tasks) | N/A |
| Number of labels (for classification tasks) | N/A |

*by task profile ID 2010-2022.xlsx*

| Size of dataset | 183 KB |
| :---- | :---- |
| Number of instances | 16897 |
| Number of fields  | 7 |
| Labeled classes (for classification tasks) | N/A |
| Number of labels (for classification tasks) | N/A |




*Collection Process*

* What mechanisms or procedures were used to collect the data (e.g., API, artificially generated, crowdsourced \- paid, crowdsourced \- volunteer, scraped or crawled, survey, forms, or polls, taken from other existing datasets, provided by the client, etc)? How were these mechanisms or procedures validated?  
  * We inherited the data from the previous semster. 
* If the dataset is a sample from a larger set, what was the sampling strategy (e.g., deterministic, probabilistic with specific sampling probabilities)?  
  * N/A
* Over what timeframe was the data collected? Does this timeframe match the creation timeframe of the data associated with the instances (e.g., recent crawl of old news articles)? If not, please describe the timeframe in which the data associated with the instances was created.   
  * Full year records for 2016, 2017, 2019, and 2020. 

*Preprocessing/cleaning/labeling* 

* Was any preprocessing/cleaning/labeling of the data done (e.g., discretization or bucketing, tokenization, part-of-speech tagging, SIFT feature extraction, removal of instances, processing of missing values)? If so, please provide a description. If not, you may skip the remaining questions in this section.   
  * No general cleaning, all of it was specific to question that needed to be answered.    
* Were any transformations applied to the data (e.g., cleaning mismatched values, cleaning missing values, converting data types, data aggregation, dimensionality reduction, joining input sources, redaction or anonymization, etc.)? If so, please provide a description.   
  * There were no transformations to the data itself.  
* Was the “raw” data saved in addition to the preprocessed/cleaned/labeled data (e.g., to support unanticipated future uses)? If so, please provide a link or other access point to the “raw” data, this could be a link to a folder in your GitHub Repo, Spark\! owned Google Drive Folder for this project, or a path on the SCC, etc.  
  * Yes the raw data is still the same: https://drive.google.com/drive/u/0/folders/1DJQOvZElgyR01cb_-ueYFSdkojvCWm5J
* Is the code that was used to preprocess/clean the data available? If so, please provide a link to it (e.g., EDA notebook/EDA script in the GitHub repository).   
  * N/A

*Uses* 

* What tasks has the dataset been used for so far? Please provide a description.   
  * Answering the questions that the client asked.  
* What (other) tasks or applications could the dataset be used for? Wh  
  * Answering any other questions the client asks, predicting action taken based on allegation for sustained disposition.
* Is there anything about the composition of the dataset or the way it was collected and preprocessed/cleaned/labeled that might impact future uses?   
  * The descriptions in the dataset are sometimes incomplete, which means it requires care when doing NLP.  
* Are there tasks for which the dataset should not be used? If so, please provide a description.  
  * None.

*Distribution*

* Based on discussions with the client, what access type should this dataset be given (eg., Internal (Restricted), External Open Access, Other)?  
  * External Open Access

*Maintenance* 

* If others want to extend/augment/build on/contribute to the dataset, is there a mechanism for them to do so? If so, please provide a description or a link to the code.  
  * In order to extend the dataset, one can convert the missing years in the PDF: https://drive.google.com/drive/u/0/folders/1DJQOvZElgyR01cb_-ueYFSdkojvCWm5J

*Other*

* Is there any other additional information that you would like to provide that has not already been covered in other sections?  
  * N/A
