import pandas as pd
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field
from langchain_core.output_parsers import PydanticOutputParser
import getpass
import os
import openai 
from dotenv import load_dotenv

load_dotenv()  
openai_api_key = os.getenv('OPENAI_API_KEY') 



policy = """PART I: SPECTRUM OF DISCIPLINE

A. TYPES OF SANCTIONS used by the Boston Police Department include the following:

Sec. 6 Oral Reprimands: Oral reprimands are given by supervisors for minor violations of the Rules and Procedures, such as improper uniform or reporting late for duty. These are informal censures without prior notice.

Sec. 7 Written Reprimands: Written reprimands are issued for minor offenses where oral reprimands have been ineffective or other minor offenses under Rule 102 with mitigating circumstances. These are recorded in the personnel file and may require a hearing if requested by the officer.

Sec. 8 Disciplinary Probation: At the Commissioner’s discretion, disciplinary probation can be imposed for Rule violations. If violations occur while on probation, it may result in increased severity of sanctions.

Sec. 9 Punishment Duty: Massachusetts General Laws authorize the imposition of unpaid, extra duty for specific violations of the Rules. This duty must not be demeaning, unduly fatiguing, or outside the officer’s job classification.

Sec. 10 Suspensions: Suspensions are unpaid, temporary removals from duty for specific offenses under Rule 102. Suspensions of five days or fewer can be imposed immediately for specific offenses without a prior hearing. Longer suspensions require a hearing and Commissioner approval.

Sec. 11 Discharge or Reduction in Rank: Discharge or rank reduction is the most severe disciplinary measure and can only be imposed after a formal hearing and the Commissioner’s approval.

B. PROGRESSIVE DISCIPLINE

Sec. 12 Progressive Discipline: Progressive discipline is applied by escalating disciplinary actions for repeated offenses. This includes warnings, reprimands, and stricter sanctions as offenses continue.

Sec. 13 Discretion in Progressive Discipline: It is not necessary to exhaust all disciplinary stages or follow a fixed progression. Discipline should be tailored to the situation, and severity may vary.

E. SUSPENSION FOR FIVE DAYS OR LESS

Sec. 32 Offenses Covered by the Five-Day Rule: Specific offenses qualify for immediate suspension of five days or less. Offenses include:

1. Fighting or quarreling with members of the force.
2. Negligent use or discharge of a firearm without causing injury.
3. Engaging in unlawful gambling.
4. Failure to fulfill basic patrol duties or care for equipment.
5. Failure to report for duty, respond to calls, or maintain proper uniform and grooming standards.
6. Unauthorized use of alcohol on duty, or off-duty if it results in unfit conduct or incapacity for duty.

Sec. 33 Subsequent Offenses: Repeated offenses within specific time frames escalate disciplinary action to formal hearings. Examples include:

1. Two offenses in one year, such as negligent firearm handling, property damage, failure to stay awake on duty, or untruthfulness in reports.
2. Failure to report serious felonies or other major violations as listed.

PART II: PROCEDURES

Sec. 36 Punishment Duty: Punishment duty is additional, unpaid duty assigned as disciplinary action. It must be productive and not unduly fatiguing or demeaning. Written consent is required if punishment duty is assigned outside of regular working hours.

Sec. 37 Reporting Punishment Duty: Commanding officers must report completed punishment duty to the Bureau of Professional Standards and Development.

Sec. 38 Appeal from Punishment Duty: An officer assigned punishment duty has the right to appeal through the hearing process.

"""



os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

CHROMA_PATH = "/Users/abdelazimlokma/Desktop/Desktop/Uni/Fall 24/CS 549 ML SPARK/BPD Complaints Project/Untitled/ml-nlgma-ia-complaints/LLM_Assesment_Model/chromadb"
input_path = "/Users/abdelazimlokma/Desktop/Desktop/Uni/Fall 24/CS 549 ML SPARK/BPD Complaints Project/Untitled/ml-nlgma-ia-complaints/LLM_Assesment_Model/COMPLAINTS CONVERTED - 2016,17,19,20_corrected_file_final-Spark-spring2024 - COMPLAINTS CONVERTED - 2016,17,19,20_corrected_file_final-Spark-spring2024.csv"
output_path = "/Users/abdelazimlokma/Desktop/test/TEST.csv"

# Define the data structure.
class ComplaintAssessment(BaseModel):
    disposition: str = Field(description="Disposition of the case (e.g., Sustained, Not Sustained, Unfounded, Exonerated)")
    action_taken: str = Field(description="Action taken if any (e.g., Type of reprimand)")
    days_suspended: int = Field(default=0, description="Number of days suspended if applicable")
    reasoning: str = Field(description= "Your step by step reasoning for why the disposition and action taken are justified")


output_parser = PydanticOutputParser(pydantic_object=ComplaintAssessment)

prompt_template = PromptTemplate(
    template="""You are an unbiased Internal Affairs Officer, your goal is to assess complaints against officers for signs of misconduct. 
Please refer to the following rules and procedures as a guideline for your assessment (these rules may or may not be relevant, use your judgement to determine if it is). 
Based on the description provided by the complainant of the incident, and the relevant rules that officers should follow, please make an assessment of the case and return one
of the following values for your disposition:

Disposition:
- Sustained: the investigation disclosed sufficient evidence to prove the allegation by a
preponderance of the evidence.
- Exonerated: the alleged incident did occur, but the actions of the Officer were justified, legal
and proper.

If your disposition is "Sustained," please use the Department Infraction Policy to determine what type of reprimand the officer should receive, 
and if the reprimand is a suspension, specify the number of days suspended.

Allegation of Description - this is what the officer was accused of:
{allegation}

Complaint Description - the description submitted by the complainant: 
{complaint}

Relevant Police Dept. Rules:
{rules}

Department Infraction Policy:
{infraction_policy}

---

{format_instructions}
""",
    input_variables=["allegation", "complaint", "rules", "infraction_policy"],
    partial_variables={"format_instructions": output_parser.get_format_instructions()},
)



def main():
    model = ChatOpenAI(model_name='gpt-4', temperature=0, openai_api_key=openai_api_key)
    input_df = convert_to_df(input_path)
    assessments_df = generate_ai_assessment_df(input_df, model)
    save_df_to_csv(assessments_df, output_path)

def generate_ai_assessment_df(input_df, model):
    ret = pd.DataFrame(columns=['IA No', 'Allegation', 'Description', 'Disposition', 'Action Taken', 'Days Suspended', 'Reasoning', 'Sources'])
    
    for _, row in input_df.iterrows(): 
        ia_no = row['IA No']
        allegation = row['Allegation']
        desc = row['Description']
        
        # Step 1: Summarize the description using ChatGPT
        summary = summarize_description(desc, model)
        
        # Step 2: Query ChromaDB with the summary
        db_results, sources = fetch_from_chroma(summary, ia_no)
        
        # Generate the assessment
        prompt_and_model = prompt_template | model
        output = prompt_and_model.invoke({
            "allegation": allegation, 
            "complaint": desc,
            "rules": db_results,
            "infraction_policy": policy
        })
        
        parsed_output = output_parser.invoke(output)
        
        # Create a new row for the DataFrame
        new_row = {
            'IA No': ia_no,
            'Allegation': allegation,
            'Description': desc,
            'Disposition': parsed_output.disposition,
            'Action Taken': parsed_output.action_taken,
            'Days Suspended': parsed_output.days_suspended,
            'Reasoning': parsed_output.reasoning,
            'Sources': sources
        }
        
        ret = pd.concat([ret, pd.DataFrame([new_row])], ignore_index=True)
    return ret

def summarize_description(description, model):
    """
    Summarize the description using ChatGPT to create a concise query for the database.
    """
    summary_prompt = f"Given the description, output only the potential violations or crimes committed by the officer, do not include descriptions, only a few words per violation:\n\n{description}"
    response = model.invoke(summary_prompt)
    print("TEST",response)
    summary = response.content.strip()
    return summary

def fetch_from_chroma(query, ia_num):
    embedding_function = OpenAIEmbeddings()
    db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embedding_function)
    
    results = db.similarity_search_with_relevance_scores(query, k=3) 
    
    print("RESULTS ARE:", results)
    if len(results) == 0:
        print(f"{ia_num} - Unable to find matching results.")
        return "No Context Available", "No Sources Available"

    context_text = "\n\n---\n\n".join([doc.page_content for doc, _score in results])
    sources = [doc.metadata.get("source", None) for doc, _score in results]
    print(f"{ia_num} - Found matching results.")
    return context_text, sources

def convert_to_df(path):
    df = pd.read_csv(path)
    filtered_df = df[df['Finding'] == "Sustained"]
    specific_columns = ['IA No', 'Allegation', 'Description']
    filtered_df = filtered_df[specific_columns]
    return filtered_df

def save_df_to_csv(df: pd.DataFrame, file_path: str, index: bool = False):
    try:
        df.to_csv(file_path, index=index)
        print(f"DataFrame successfully saved to {file_path}")
    except Exception as e:
        print(f"Error saving DataFrame to CSV: {e}")

if __name__ == "__main__":
    main()