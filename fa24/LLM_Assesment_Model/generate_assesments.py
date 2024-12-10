from ast import Dict
import datetime
from pprint import pformat
import re
import pandas as pd
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field
from langchain_core.output_parsers import PydanticOutputParser, BaseOutputParser
from langchain.retrievers.multi_query import MultiQueryRetriever
import getpass
from langchain.chains import LLMChain
from typing import List
import os
import openai 
from dotenv import load_dotenv
from langchain_core.callbacks import CallbackManagerForRetrieverRun

load_dotenv()  
openai_api_key = os.getenv('OPENAI_API_KEY') 

policy = """Sec. 1 This rule is written and promulgated to be used in conjunction with Rule 102, which defines the conduct, general rights and responsibilities of Police Department Personnel. It is designed to provide maximum flexibility in the discipline process and to increase the responsiveness of the Department to the needs of the individual member and of the community.

Sec. 2 “Discipline” has too long had the connotation of simple punishment; this rule envisions a disciplinary process which incorporates the idea of training both for effective self-discipline and for a group discipline, or esprit de corps. To accomplish this design, the rule recognizes the wide spectrum of discipline and through such provisions as the five-day suspension program and the district personnel records places discipline at a level where it can respond better to the individual member.

Sec. 3 Scope: This rule is designed strictly to be procedural in nature, and is not meant to create new rights or duties not previously granted by law or contract. For example, CETA employees, probationary employees, and provisional employees shall continue to be governed by the respective rules and laws pertaining to them, and this rule shall not apply to them where inappropriate or inconsistent with those rules or laws. This rule is also not meant to change the working conditions of members of the Department, but instead is a managerial guideline controlling administration. It does not necessarily promulgate a new set of procedures, but in most cases simply compiles existing departmental policy and practice. In addition, the special procedures relating to written reprimands, ss. 21-27 apply only to police officers covered by the Agreement between the City of Boston and the Boston Police Patrolmen’s Association. Finally, if any substantive changes in the rights and duties of employees or the Department made by future changes in the law or the contract affect sections of this rule, such changes shall notwithstanding override the affected sections.

Sec. 4 Part I of this rule, “Spectrum of Discipline,” defines the outlines of the Department’s disciplinary program. It contains a general discussion of the sanctions which may be used by the Department followed by a discussion of the concept of “Progressive Discipline.” Section C of Part I establishes district personnel records which are to be utilized in connection with progressive discipline; finally, the procedures used in three types of sanctions-written reprimands, five-day suspensions, and punishment duty are specifically detailed, to provide for uniformity of treatment under the discipline rule. 

PART I: SPECTRUM OF DISCIPLINE

A. TYPES OF SANCTIONS used by the Boston Police Department include the following:

Sec. 6 Oral Reprimands: Oral reprimands, given by supervisors for minor violations of the Rules and Procedures, such as improper uniform or reporting late for duty, are simply spoken censures or reproofs. While a notation that an oral reprimand was given is entered into the district permanent personnel record, no record of the reprimand goes into the permanent personnel file. The rule contemplates that such reprimands will be given on an informal basis without any form of prior notice.

Sec. 7 Written Reprimands: Written reprimands are issued either for minor offenses committed by employees for whom oral reprimands have proven ineffective, or for other offenses under Rule 102 which are accompanied by ameliorating circumstances. The reprimand is entered into the permanent personnel file. In situations in which an employee has the right to a hearing with respect to a written reprimand, the procedures for such a hearing are described below in part D, ss. 21-27. Section 21 of this rule establishes the guideline for determining which employees have such a right.

Sec. 8 Disciplinary Probation: At the option of the Commissioner, disciplinary probation may be imposed upon an employee for violations of the Rules and Procedures. If just cause is found in any disciplinary action taken against an employee while on such probation, the probation shall be taken into account in determining the severity of the sanction imposed. Where the employee is a police officer, covered by the Collective Bargaining Agreement, the procedures which are used for written reprimands (ss. 21-27) shall be followed prior to imposition of disciplinary probation unless the employee on probation shall fulfill such conditions as the Commissioner may order, and failure to fulfill such conditions shall render the employee liable for further disciplinary action.

Sec. 9 Punishment Duty: Massachusetts General Laws, C. 31, s. 62 authorize the imposition of punishment duty upon sworn personnel. Such duty is extra, unpaid duty assigned above and beyond an officer’s normal hours by the officer’s commander for violations of the Rules and Procedures. Such duty shall not be demeaning, unduly fatiguing, nor outside of the scope of the officer’s job classification. The procedures used for punishment duty are described below in part F, ss. 36-39.

Sec. 10 Suspensions: Suspensions are periods of time during which an employee is relieved of duty and for which the employee is not paid. Suspensions for a period which does not exceed five days may be imposed without a prior hearing either by the Commissioner or by persons designated this authority by the Commissioner. In addition, if the employee to be suspended is tenured under the Civil Service Law, such a suspension may only be imposed for specific offenses, as outlined below in part E, ss. 28-35. Only the Commissioner may impose a suspension of more than five days, and then only after the procedures designated in part V, ss. 56-63 below, have been followed.
Employees of the Boston Police Department may also be relieved from duty with pay. Such action is not a disciplinary action, but is designed to maintain the efficiency of the force if for some reason an employee is rendered unfit for duty. In such a case, the Commissioner may relieve the employee from duty with pay.

Sec. 11 Discharge or Reduction in Rank: An employee may be discharged or reduced in rank only by the Police Commissioner.

B. PROGRESSIVE DISCIPLINE

Sec. 12 Persons who utilize this disciplinary rule shall apply the concept of progressive discipline. Progressive discipline means that progressively stricter disciplinary action shall be taken against persons who persist in violations of the Rules and Procedures. Such a program serves a training function, in that, for a first time violation, an employee may be warned or given a relatively light sanction as an indication that the Department does not condone such action. Upon repetition, then, it is assumed that the employee knows that the violation is wrong, and will receive more harsh sanction.

Sec. 13 It is not necessary for the proper implementation of progressive discipline that all stages of discipline be exhausted, nor that progressive discipline start at any one level or proceed with any particular incrementation. Much is left open to the discretion of the person imposing the discipline, it is simply to be recalled that progressive discipline be used as a guiding precept.

Sec. 32 Offenses Covered by the Five-Day Rule: The following offenses are subject to the Five Day rule, and may be disciplined by imposition of immediate suspension of not more than five days. If an employee commits an offense not on this list, that offense may not form the basis of an immediate suspension.

1. Rule 102 s. 3:
a. Fighting or quarreling with members of the force; b. Negligent use of a firearm, providing no injury or death resulted from the misuse; c. Negligent discharge of a firearm, providing no injury or death resulted from the discharge; d. Participation in unlawful games of chance or gambling.

2. Rule 102, s. 4:
a. Failure to properly patrol beat or section; b. Failure to properly cover school crossings; c. Failure to properly care for assigned equipment, damaging or losing same due to carelessness; d. Willfully damaging police department property; e. Interference with police radio broadcasting; f. Improperly turning off police radio; g. Failure to remove keys from patrol car when left unattended; h. Failure to report as witness when duly notified or subpoenaed; i. Failure to notify Operations Division of availability for assignment

3. Rule 102 s. 5: Failure to properly maintain a copy of the rules book.

4. Rule 102 s. 6:
a. Failure to properly supervise subordinates; b. Failure to prefer disciplinary charges or take appropriate disciplinary action.

5. Rule 102 s. 7: Failure to report their place of residence and telephone number or change in either of them.

6. Rule 102 s. 8: Failure to obey and comply with all rules, orders and other directives of the Department and of superior officers, whether written or oral.

7. Rule 102 s. 9:
a. Failure to be civil and respectful, courteous and considerate toward all members of the Department and the general public; b. Use of epithets or terms that tend to denigrate a particular race or ethnic group except when necessary in police reports or testimony.

8. Rule 102 s. 10:
a. Failure to report for duty; b. Unauthorized absence from duty; c. Failure to be mentally and physically fit to perform duty; d. Failure to be in proper uniform and properly equipped.

9. Rule 102 s. 11: Failure to be properly groomed.

10. Rule 102 s. 12: Failure to remain awake and alert while on duty.

11. Rule 102 s. 13:
a. Drinking of alcoholic beverages while on duty unless it is necessary to gain evidence and is under the order of a superior officer; b. Reporting for duty while under the influence of alcoholic beverages to any degree whatever or with an odor of alcohol on one’s breath.

12. Rule 102 s. 14:
a. Consumption of alcoholic beverages while off duty to the extent that it results in obnoxious behavior that would tend to discredit the officer of the Department or would render the officer unfit to report for the next regular tour of duty. b. Consumption of alcoholic beverages while in uniform or while wearing any part of the uniform.

13. Rule 102 s. 17: Failure to respond to a radio call or to the request of a civilian.

14. Rule 102 s. 18: Engaging in personal business while on duty.

15. Rule 102 s. 20: Failure to give prescribed identification.

16. Rule 102 s. 21: Soliciting from the general public money, gifts, or other things of value for charitable or testimonial purposes, or otherwise using identity as a police officer for such purposes.

17. Rule 102 s. 22: Seeking or accepting food and/or drink from any individual, merchant or business establishment, when it can be construed to involve the position as an employee of the Boston Police Department.

18. Rule 102 s. 23: Submitting false information in an oral or written report or in response to a B.I.S. inquiry.

19. Rule 102 s. 25: Failure to report any serious felonies or less serious crime that comes to the employee’s attention.

20. Rule 102 s. 28: Recommending any employment or procurement of a particular service or product except in the transaction of personal business or when proceeding in accordance with established Departmental procedure.

21. Rule 102 s. 34: Failure to come to the aid of a fellow officer in an emergency if, 
in the course of carrying out his official duties, that officer is in need of assistance.

22. Rule 102 s. 35: Receipt of excessive moving vehicle violations or excessive unpaid parking violation tickets.

23. Rule 102 s. 37: Intervening in a situation requiring police attention when the officer’s family and/or friend(s) are involved except in the case of an emergency.

24. Rule 102 s. 38: Failure to report the questionable behavior of a fellow officer.

25. Miscellaneous offenses:
a. Reckless driving;b. Unreported paid details; c. Failure to maintain proper records, such as the district control log; d. Misuse of sick time; e. Overtime abuses. 

Sec. 33 Subsequent Offenses: If the employee persists continually in the violation of the rules, then the person delegated the authority to suspend shall recommend the matter for a disciplinary hearing. Furthermore, certain offenses are considered major if repeated within certain periods and are to be immediately recommended for disciplinary hearing. The offenses are:

1. Two offenses within one year (365 days):
a. Negligent handling of a firearm;
b. Willfully damaging police equipment;
c. Interfering with police broadcasting;
d. Failure to remain awake while on duty;
e. Seeking and/or accepting food or drink when it can be construed to involve position as Department employee;
f. Untruthfulness in written or oral reports or in response to B.I.S. investigations;
g. Failure report felonies.

2. Two offenses within two years (730 days):
a. Negligent discharge of a firearm; b. Failure to come to the aid of a fellow officer in an emergency.
3. Third offense in one year: Failure to report as a witness when duly notified or subpoenaed.


F. PUNISHMENT DUTY:

Sec. 36 Punishment duty may be assigned to any officer of the Department by his commanding officer or by the Police Commissioner. Such duty shall be performed under the direction of the officer’s commanding officer.

Sec. 37 Punishment duty must be useful work, whether as an addition to the strength of the force, or as a relief for other employees who have worked hard and faithfully. No suggestion of favoritism shall attach to either the assignment of the duty or to the reliefs created by the duty. Punishment duty must be assigned so that the employee under punishment shall not suffer undue fatigue or be otherwise unfit for regular or extra work; and except with the employee’s written consent no more than seven consecutive hours of punishment duty shall be performed at any one time, or more than fourteen hours in four consecutive days, or more than twentyone hours in seven consecutive days. Neither shall the employee be compelled, without written consent, to perform such duty within two hours before or after a tour of regular or special duty."""


class LineListOutputParser(BaseOutputParser[List[str]]):
    """Output parser for a list of lines."""

    def parse(self, text: str) -> List[str]:
        lines = text.strip().split("\n")
        return list(filter(None, lines))  # Remove empty lines
    

rule_categories = [
    "Administration & Personnel",
    "Emergency & Critical Incident Management",
    "Media & Information Management",
    "Use of Force & Weapons",
    "Awards, Uniforms & Equipment",
    "Records and Documentation",
    "Evidence and Property Handling",
    "Arrest, Detention, and Custody Procedures",
    "Court and Judicial Procedures",
    "Dispatch, Communication & Reporting",
    "Special Protective and Enforcement Procedures",
    "Licensing & Regulatory Functions",
    "Technology & Devices"
]


class CustomMultiQueryRetriever(MultiQueryRetriever):
    categories: list = Field(default_factory=list)

    def __init__(self, llm_chain, retriever):
        """
        Initialize the CustomMultiQueryRetriever with categories, LLM chain, and a retriever.
        
        Args:
            llm_chain: The LLM chain used for generating queries.
            retriever: A retriever instance for document retrieval.
        """
        # Initialize the parent class with required fields
        super().__init__(retriever=retriever, llm_chain=llm_chain)

        # Initialize additional fields
        self.categories = rule_categories

    def generate_queries(self, question):
        """
        Generate queries based on user input and assign categories using metadata.

        Args:
            question: The user query.

        Returns:
            Dictionary with the entire response and a list of queries under the "Query" key.
        """
        response = self.llm_chain.invoke(question)
        print("Response:", response)

        if isinstance(response, list):
            response = "\n".join(response)

        lines = response.strip().split("\n")

        # Initialize dictionary to store the entire response and queries
        response_dict = {
            "Allegations": [],
            "Descriptions": [],
            "Categories": [],
            "Query": []
        }

        for i in range(0, len(lines), 4):
            try:
                response_dict["Allegations"].append(
                    lines[i].split(": ", 1)[1].strip('"'))
                response_dict["Descriptions"].append(
                    lines[i + 1].split(": ", 1)[1].strip('"'))
                response_dict["Categories"].append(
                    lines[i + 2].split(": ", 1)[1].strip('"'))
                response_dict["Query"].append(
                    lines[i + 3].split(": ", 1)[1].strip('"'))
            except IndexError:
                print("Error parsing lines at index:", i)

        return response_dict

    def retrieve_documents(self, queries, db):
        """
        Retrieve documents using the retriever for the generated queries.

        Args:
            queries: Dictionary containing a list of natural language queries under the "Query" key.

        Returns:
            List of unique documents matching the queries.
        """
        all_documents = []
        for ind in range(len(queries["Query"])):
            # Perform the retrieval using the retriever
            metadata_filter = {'rule_category': queries["Categories"][ind]}

            documents = db.similarity_search_with_relevance_scores(
                queries["Query"][ind], k=10, filter=metadata_filter)
            
            relevant_docs = [doc for doc in documents if doc[1] >= 0.6]
            all_documents.extend(relevant_docs)

        # Deduplicate results
        unique_documents = {
            doc[0].page_content: doc
            for doc in all_documents
        }.values()
        return list(unique_documents)

class ComplaintAssessment(BaseModel):
    disposition: str = Field(description="Disposition of the case (e.g., Sustained, Exonerated)")
    action_taken: str = Field(description="Action taken if any (e.g., Type of reprimand, this can include: Oral Reprimand, Written Reprimand, Disciplinary Probation, Suspension, Reduction in Rank, Discharge (Termination), Discharge with Charges Pending (Termination with Charges Pending))")
    days_suspended: int = Field(default=0, description="Number of days suspended if the reprimand is a Suspension (Must input a number)")
    reasoning: str = Field(description= "Your step by step reasoning for why the disposition and action taken are justified")

output_parser = PydanticOutputParser(pydantic_object=ComplaintAssessment)
prompt_template = PromptTemplate(
    template="""You are an unbiased Internal Affairs Police Commissioner. Your goal is to assess complaints against officers for signs of misconduct. As an IA investigator, you must objectively investigate each case to its logical conclusion, following the evidence wherever it may lead.
Please refer to the following rules and procedures as a guideline for your assessment. Based on the description provided by the complainant of the incident, and the relevant rules that officers should follow, please make an assessment of the case and return one of the following values for your disposition:
**Disposition**:

- **Sustained**: The investigation disclosed sufficient evidence to support allegations in the complaint.
- **Exonerated**: The alleged incident did occur, but the actions of the officer were justified, legal, and proper (the officer did not violate any of the rules).

**Chain-of-Thought Instructions**:
1. **Review the Complaint**:
   - Carefully read the complaint description and the specific allegations against the officer.
   - Note any details that indicate a potential violation of departmental rules or criminal laws.

2. **Cross-Reference with Policies**:
   - Compare the officer's alleged actions with the relevant police department rules provided.
   - Consider which rules are most relevant to the case incident, some rules will me more relevant than others.
   - Determine if any rules were violated based on the incident description.

3. **Assess Previous Offenses**:
   - Examine the officer's prior offenses and the time elapsed since those incidents.
   - Determine if the current allegation represents a repeat offense, which may warrant progressive discipline.

4. **Evaluate Severity**:
   - Assess whether the officer's actions constitute a criminal act or a policy violation.
   - Recognize that criminal actions should be treated very harshly, as they undermine public trust and the integrity of the police force. Actions that are considered criminal, and not just violations of departmental policies, should be treated very harshly. Such actions may require severe disciplinary actions up to and including "Discharge with Charges Pending."

5. **Determine Disposition**:
   - Based on the evidence, decide if the disposition is "Sustained" or "Exonerated."

6. **Recommend Reprimand (if Sustained)**:
   - If "Sustained," use the Department Infraction Policy (Rule 109) to recommend an appropriate reprimand.
   - Consider the severity of the offense, previous disciplinary history, and whether progressive discipline applies.
   - For criminal acts, recommend severe punishments such as "Discharge with Charges Pending."
   - If recommending a suspension, specify the number of days. 

**Important**:
- Maintain professionalism and objectivity throughout your assessment.
	-	Ensure compliance with all departmental policies and legal considerations.

**Allegations of Description**:
{allegations}
**Complaint Description**:
{complaint}
**Officer Name**:
{officer_name}
**Previous Offenses**:
{prev_offenses}
**Relevant Police Dept. Rules**:
{rules}
**Department Infraction Policy (Rule 109)**:
{infraction_policy}
---
**Format Instructions**: 
Ensure you return **only** a valid JSON object. Do not include text in your response outside of the JSON object.
{format_instructions}
---
""",
    input_variables=["allegations", "complaint", "prev_offenses", "rules", "infraction_policy", "officer_name"],
    partial_variables={"format_instructions": output_parser.get_format_instructions()},
)
chroma_prompt = PromptTemplate(
    input_variables=["allegations", "description", "num_allegations"],
    template=(
        """You are an AI language model assistant. Your task is to analyze the following civilian complaint 
        description against a police officer and the allegations raised against the officer. Using this information:
        
        1. Identify potential acts of misconduct or crimes committed by the officer.
        2. Use metadata fields such as "rule_category", "rule_number", and "rule_name" from the Police Rulebook database to refine your analysis.
        3. Assign the most relevant category to each allegation-description combination.
        4. Generate {num_allegations} **natural language queries** to retrieve relevant sections from the Police Rulebook. 
           - Queries should describe the misconduct or rules associated with the provided categories in plain language.
           - Avoid using SQL or structured query formats.

        By generating multiple perspectives on the analysis, your goal is to help the user overcome some limitations of distance-based similarity search. Provide these alternative analyses as distinct queries, separated by newlines.
        

        Allegations made against officer: {allegations}  
        Incident description: {description}
        All categories: [
                "Administration & Personnel",
                "Emergency & Critical Incident Management",
                "Media & Information Management",
                "Use of Force & Weapons",
                "Awards, Uniforms & Equipment",
                "Records and Documentation",
                "Evidence and Property Handling",
                "Arrest, Detention, and Custody Procedures",
                "Court and Judicial Procedures",
                "Dispatch, Communication & Reporting",
                "Special Protective and Enforcement Procedures",
                "Licensing & Regulatory Functions",
                "Technology & Devices"
            ]

        Ensure your output follows this format:
            1. Allegation: "<allegation_text_1>"
               Description: "<description_1>"
               Assigned Category: "<category_1>"
               Query: "<plain_language_query_text_1>"
            2. Allegation: "<allegation_text_2>"
               Description: "<description_2>"
               Assigned Category: "<category_2>"
               Query: "<plain_language_query_text_2>"
        
        The number of queries must match the total number of allegations: {num_allegations}. Keep your queries concise and focused.
        """
    )
)

    
def generate_ai_assesment_df(input_df, large_model, mini_model):
    """
    The function `generate_ai_assesment_df` processes a DataFrame of officer cases and uses 
    a language model to generate assessments for each unique officer-case combination.

    Parameters:
    - `input_df` (pandas.DataFrame): The input DataFrame containing officer cases and related details.
    - `model` (ChatOpenAI): The language model used to generate assessments.

    Functionality:
    1. Creates an empty DataFrame `ret` with specified columns to store the results.
    2. Identifies unique combinations of `IA No`, `First Name`, and `Last Name` from the input DataFrame.
    3. Converts the 'Received date' column to datetime format and sorts the unique combinations by date (oldest to newest).
    4. Iterates over each unique officer-case combination:
    - Extracts relevant details such as `ia_no`, `first`, `last`, `allegation`, and `received_date`.
    - Calls `get_allegations_and_description` to retrieve a combined string of all allegations and the case description.
    - Uses `fetch_from_chroma` to retrieve related rules and sources using the allegations and description.
    - Calls `get_other_officer_case_info` to retrieve a list of previous cases for the same officer.
    - Converts the relevant cases list into a formatted string using `pformat`.
    - Constructs a prompt with all relevant inputs (allegations, description, previous cases, rules, and infraction policy).
    - Invokes the language model to generate an assessment.
    - Parses the model output into structured fields: `Disposition`, `Action Taken`, `Days Suspended`, and `Reasoning`.
    5. Appends a new row to the `ret` DataFrame for each unique officer-case combination.
    6. Returns the final DataFrame containing all AI-generated assessments.

    Returns:
    - `pandas.DataFrame`: A DataFrame with the following columns:
        - 'IA No': Internal Affairs number for the case.
        - 'First Name' : Officer's first name.
        - 'Last Name' : Officer's last name.
        - 'Allegations': All allegations combined as a string.
        - 'Description': Description of the case.
        - 'Relevant Cases': A list of previous cases for the officer.
        - 'Rules': The rules returned by chroma DB.
        - 'Disposition': The model-assessed disposition of the case.
        - 'Action Taken': The disciplinary action recommended by the model.
        - 'Days Suspended': Number of days suspended, if applicable.
        - 'Reasoning': The reasoning provided by the model for the assessment.
        - 'Sources': File names retrieved from Chroma related to the case.
    """
    ret = pd.DataFrame(columns=[
        'IA No',
        'First Name',
        'Last Name',
        'Allegations',
        'Description',
        'Relevant Cases',
        'Rules',
        'Disposition (Predicted)',
        'Disposition (Actual)',
        'Action Taken (Predicted)',
        'Action Taken (Actual)',
        'Days Suspended (Predicted)',
        'Days Suspended (Actual)',
        'Reasoning',
        'Sources'
    ])


    unique_combinations = input_df.drop_duplicates(
    subset=['IA No', 'First name', 'Last name'])

    unique_combinations['Received date'] = pd.to_datetime(
        unique_combinations['Received date'], format="%m/%d/%Y")


    # Sort by date (from oldest to newest)
    unique_combinations = unique_combinations.sort_values(
        by='Received date', ascending=True)
    
    for _, row in unique_combinations.iterrows():
        ia_no = row['IA No']  #store col vals as vars
        first = row['First name']
        last = row['Last name']
        allegation = row['Allegation']
        punishment_act = row['Action taken']
        disposition_act = row['Disposition']
        recieved_date = row['Received date']
        days_susp_act = row['Days or hours suspended']
        description, all_allegations = get_allegations_and_description(input_df, ia_no, first, last)
        db_results, sources = fetch_from_chroma(
            all_allegations, description, ia_no, mini_model)
 
        
        relavant_cases = get_prev_officer_case_info(
            input_df, ia_no, first, last, recieved_date)
        #convert to string 
        relavant_cases_str = "\n".join([pformat(item) for item in relavant_cases])


        prompt_and_model = prompt_template | large_model
        
        output = prompt_and_model.invoke({
                "allegations": all_allegations, #pass in all allegations against officer
                "complaint": description,
                "prev_offenses": relavant_cases_str,
                "rules": db_results,  # TODO: Change this
                "infraction_policy" : policy, #TODO: Change this
                "officer_name": first + " " + last
                })
        
        parsed_output = output_parser.invoke(output)

        new_row = { #TODO: may need to output one row for each allegation/ or change output format entirely 
            'IA No': ia_no,
            'First Name': first,
            'Last Name': last,
            'Allegations': all_allegations,
            'Description': description,
            'Relevant Cases': relavant_cases,
            'Rules': db_results,
            'Disposition (Predicted)': parsed_output.disposition,
            'Disposition (Actual)': disposition_act,
            'Action Taken (Predicted)': parsed_output.action_taken,
            'Action Taken (Actual)': punishment_act,
            'Days Suspended (Predicted)': parsed_output.days_suspended,
            'Days Suspended (Actual)': days_susp_act,
            'Reasoning': parsed_output.reasoning,
            'Sources': sources
        }

        ret = pd.concat([ret, pd.DataFrame([new_row])], ignore_index=True)
    return ret

def get_allegations_and_description(input_df, ia_no, first, last):
    """
    The function `get_allegations_and_description` retrieves the allegations and description 
    associated with a specific officer and case combination from a given DataFrame.

    Parameters:
    - `input_df` (pandas.DataFrame): The input DataFrame containing case data.
    - `ia_no` (int): The Internal Affairs (IA) number for the case.
    - `first` (str): The first name of the officer.
    - `last` (str): The last name of the officer.

    Functionality:
    1. Filters the `input_df` to find rows that:
    - Match the specified `ia_no`, `first`, and `last` name.
    - Have a 'Finding' value of "Sustained".
    2. If no matching rows are found, returns `None` for both the description and allegations.
    3. Extracts the description of the first matching row.
    4. Combines all allegations against the officer in the matching rows into a single string, 
    separated by commas.

    Returns:
    - tuple:
    - `description` (str): The description from the first matching row.
    - `allegations_list` (list): A list of all allegations, or `None` if no matches are found.
    """

    # Find all rows relating to this officer & case, ensuring 'Sustained' findings
    matching_row = input_df.loc[
        (input_df['IA No'] == ia_no) &
        (input_df['First name'] == first) &
        (input_df['Last name'] == last) &
        (input_df['Finding'] == 'Sustained')
    ]

    if matching_row.empty:
        return None, None  # Return None if no matching rows are found

    # Keep the description of the first instance
    description = matching_row['Description'].iloc[0]

    # Get all allegations against the officer in this case and join them into a string
    allegations_list = matching_row['Allegation'].tolist()

    return description, allegations_list
    
def get_prev_officer_case_info(input_df, ia_no, first, last, og_date):
    """
    Extracts information about previous cases related to the officer.

    Parameters:
    - input_df (pd.DataFrame): The input DataFrame containing officer cases.
    - ia_no (int): The IA number of the current case being reviewed.
    - first (str): The first name of the officer.
    - last (str): The last name of the officer.
    - og_date (str): The date of the current case in MM/DD/YYYY format.

    Returns:
    - list: A list of dictionaries, where each dictionary contains:
        - Allegation (str): The allegation from the case.
        - Punishment (str): The punishment assigned in the case.
        - Days Difference (int): The difference in days between the current case and the other case.
    """
    # Find all rows relating to the officer but not the current case
    # Ensure og_date is converted to a datetime object
    og_date_dt = pd.to_datetime(og_date, format="%m/%d/%Y")

    # Find all rows relating to the officer but not the current case
    related_cases = input_df.loc[
        (input_df['IA No'] != ia_no) &
        (input_df['First name'] == first) &
        (input_df['Last name'] == last) &
        (input_df['Disposition'] == 'Sustained') &  # Ensure cases are valid
        # Only consider cases that occured before the current case
        (pd.to_datetime(input_df['Received date'],
         format="%m/%d/%Y") < og_date_dt)
    ]

    if related_cases.empty:
        return []

    # Calculate date differences
    date_differences = calculate_date_differences(
        og_date_dt, related_cases['Received date'])

    # Build a list of dictionaries connecting allegations, punishments, and days difference
    case_info = []
    for _, row in related_cases.iterrows():
        case_info.append({
            "Allegation": row['Allegation'],
            "Punishment": row['Action taken'],
            # Access corresponding days difference
            "Days Difference": date_differences.loc[row.name]
        })

    return case_info

def calculate_date_differences(og_date, other_dates):
    """
    Calculates the date differences between the original date and other dates.

    Parameters:
    - og_date (str): The original date in MM/DD/YYYY format.
    - other_dates (pd.Series): Series of other dates in MM/DD/YYYY format.

    Returns:
    - pd.Series: Differences in days as integers.
    """
    og_date = pd.to_datetime(og_date, format="%m/%d/%Y")
    other_dates = pd.to_datetime(other_dates, format="%m/%d/%Y")
    return (og_date - other_dates).dt.days  # Keep as pandas Series
       
def fetch_from_chroma(allegations, description, ia_num, mini_model,k=2):
    """
    Fetches relevant documents from Chroma using Maximal Marginal Relevance (MMR).

    Parameters:
    - query (str): The query string.
    - ia_num (int): Internal Affairs number for logging/debugging.
    - k (int): Number of results to fetch, set to 3 by default.
    - lambda_mult (float): MMR diversity parameter. Values closer to 1 prioritize diversity, closer to 0 prioritize relevance.

    Returns:
    - context_text (str): Combined context text from retrieved documents.
    - sources (list): List of source metadata.
    """

    embedding_function = OpenAIEmbeddings()
    CHROMA_PATH = "/Users/abdelazimlokma/Desktop/Desktop/Uni/Fall 24/CS 549 ML SPARK/BPD Complaints Project/Untitled/ml-nlgma-ia-complaints/LLM_Assesment_Model/chromadb"
    db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embedding_function)
    
    print("ASSESSING CASE:", ia_num)
    
    line_output_parser = LineListOutputParser()
    
    llm_chain = chroma_prompt | mini_model | line_output_parser
    
    retriever = CustomMultiQueryRetriever(
        retriever=db.as_retriever(search_type="similarity", search_kwargs={"k": 10}), llm_chain=llm_chain
    )
    
    print("LIST OF ALLEGATIONS", allegations)

    # Invoke the retriever with the input dictionary
    chroma_queries = retriever.generate_queries({
        "allegations": ", ".join(allegations),
    "description": description,
    "num_allegations": str(len(allegations))
    })
    
    
    print("fetching relevant rules from ChromaDB...")
    results = retriever.retrieve_documents(chroma_queries, db)


    if len(results) == 0:
        print(f"{ia_num} - Unable to find matching results.")
        return "No Context Available", "No Sources Available"

    context_text = "\n\n---\n\n".join([doc[0].page_content for doc in results])
    sources = [doc[0].metadata.get("source", None) for doc in results]
    print(f"{ia_num} - Found matching results.")
    return context_text, sources

    
def convert_to_df(path, testing=False):
    """
    The function `convert_to_df` reads a CSV file, filters its rows to ensure only cases that have
    enough evidence to investigate are retained, all other cases are dropped, 
    returns a DataFrame with selected columns (if testing mode is activated). 

    Parameters:
    - `path` (str): The file path to the CSV file.
    - `testing` (bool): A flag indicating whether to sample a subset of the data for testing purposes. 
    Defaults to `False`.

    Functionality:
    1. Reads the CSV file from the provided `path` into a pandas DataFrame.
    2. Filters rows to include only those where the 'Finding' column has the value "Sustained".
    3. Keeps only the specified columns defined in `specific_columns` (e.g., 'IA No', 'Allegation', 'Description').
    4. If `testing` is `True`, samples 50 rows from the filtered DataFrame using a random seed of 42 for reproducibility.
    5. Returns the filtered (and possibly sampled) DataFrame.

    Returns:
    - pandas.DataFrame: A filtered DataFrame containing only the relevant rows and columns.
    """

    df = pd.read_csv(path)
    # Only consider rows where 'Finding' is 'Sustained'
    filtered_df = df[df['Finding'] == "Sustained"]
        

    # Keep only the specified columns
   
    if testing:
         # Replace with actual column names
        specific_columns = ['IA No', 'Allegation', 'Description'] 
        filtered_df = filtered_df[specific_columns]
        filtered_df = filtered_df.sample(n=50, random_state=42)
        return filtered_df

    return filtered_df


def save_df_to_csv(df: pd.DataFrame, file_path: str, index: bool = False):
    """
    Save a DataFrame to a CSV file.

    Parameters:
    - df (pd.DataFrame): The DataFrame to save.
    - file_path (str): The path where the CSV file will be saved.
    - index (bool): Whether to include the DataFrame index in the CSV file. Default is False.
    """
    try:
        df.to_csv(file_path, index=index)
        print(f"DataFrame successfully saved to {file_path}")
    except Exception as e:
        print(f"Error saving DataFrame to CSV: {e}")

    
if __name__ == "__main__":
    os.environ["LANGCHAIN_TRACING_V2"] = "true"
    os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
    input_path = "/Users/abdelazimlokma/Desktop/Desktop/Uni/Fall 24/CS 549 ML SPARK/BPD Complaints Project/Untitled/ml-nlgma-ia-complaints/LLM_Assesment_Model/LLM_test_3/20_officer_cases.csv"
    output_path = "/Users/abdelazimlokma/Desktop/Desktop/Uni/Fall 24/CS 549 ML SPARK/BPD Complaints Project/Untitled/ml-nlgma-ia-complaints/LLM_Assesment_Model/LLM_test_3/20_officer_cases_results.csv"
