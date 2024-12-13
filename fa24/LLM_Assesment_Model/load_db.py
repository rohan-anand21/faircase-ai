from langchain_community.document_loaders import DirectoryLoader
from langchain.schema import Document
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv
import openai
import os
import shutil
import re

# Load environment variables
load_dotenv()
openai.api_key = os.getenv('OPENAI_API_KEY')

CHROMA_PATH = "/Users/abdelazimlokma/Desktop/Desktop/Uni/Fall 24/CS 549 ML SPARK/BPD Complaints Project/Untitled/ml-nlgma-ia-complaints/LLM_Assesment_Model/chromadb"
DATA_PATH = "raw_db_data"

# Dictionary mapping rule numbers to their corresponding names and categories
RULES = {
    # Administration & Personnel
    "100": {"name": "Territorial Jurisdiction", "category": "Administration & Personnel"},
    "100A": {"name": "Area Boundaries", "category": "Administration & Personnel"},
    "101": {"name": "Organizational Structure", "category": "Administration & Personnel"},
    "102": {"name": "The Conduct and General Rights and Responsibilities of Department Personnel", "category": "Administration & Personnel"},
    "103": {"name": "Police Officer", "category": "Administration & Personnel"},
    "103A": {"name": "Police Officers Assigned To Department Motor Vehicles", "category": "Administration & Personnel"},
    "103B": {"name": "Sworn Personnel Assigned to Traffic Duty", "category": "Administration & Personnel"},
    "103C": {"name": "Police Officers Assigned To The Mounted Unit", "category": "Administration & Personnel"},
    "103D": {"name": "Police Officer Assigned To The Canine Unit", "category": "Administration & Personnel"},
    "103E": {"name": "Police Officers Assigned To Harbor Patrol-Harbor Master", "category": "Administration & Personnel"},
    "103X": {"name": "Police Cadets", "category": "Administration & Personnel"},
    "104": {"name": "Sergeants", "category": "Administration & Personnel"},
    "104A": {"name": "Patrol Supervisors", "category": "Administration & Personnel"},
    "105": {"name": "Lieutenants", "category": "Administration & Personnel"},
    "106": {"name": "Duty Supervisor", "category": "Administration & Personnel"},
    "107": {"name": "Area Commander", "category": "Administration & Personnel"},
    "108": {"name": "Department Hearing Officer", "category": "Administration & Personnel"},
    "109": {"name": "Discipline Procedure", "category": "Administration & Personnel"},
    "109A": {"name": "Mediation Program", "category": "Administration & Personnel"},
    "110": {"name": "Absence From Duty", "category": "Administration & Personnel"},
    "111": {"name": "Substance Abuse Policy", "category": "Administration & Personnel"},
    "112": {"name": "Defining Departmental Written Directives", "category": "Administration & Personnel"},
    "113": {"name": "Public Integrity Policy", "category": "Administration & Personnel"},
    "113A": {"name": "Bias-Free Policing Policy", "category": "Administration & Personnel"},
    "113B": {"name": "Transgender Policy", "category": "Administration & Personnel"},
    "114": {"name": "Harassment Policy", "category": "Administration & Personnel"},

    # Emergency & Critical Incident Management
    "200": {"name": "Critical Incident Management", "category": "Emergency & Critical Incident Management"},
    "201": {"name": "Boston Police Department Homeland Security Advisory System", "category": "Emergency & Critical Incident Management"},
    "202": {"name": "Picketing, Strikers And Labor Disputes", "category": "Emergency & Critical Incident Management"},
    "203": {"name": "Handling Of Accident Victims And Emergency Medical Cases", "category": "Emergency & Critical Incident Management"},
    "203A": {"name": "Processing and Executing Applications for Involuntary Hospitalization and Warrants of Apprehension", "category": "Emergency & Critical Incident Management"},
    "204": {"name": "Procedures To Follow In Sexual Assault Cases", "category": "Emergency & Critical Incident Management"},
    "205": {"name": "Death Investigation", "category": "Emergency & Critical Incident Management"},
    "206": {"name": "Improvised Explosive Devices (IED)", "category": "Emergency & Critical Incident Management"},

    # Media & Information Management
    "300": {"name": "Office Of Media Relations - Release Of Official Information", "category": "Media & Information Management"},

    # Use of Force & Weapons
    "301": {"name": "Pursuit Driving", "category": "Use of Force & Weapons"},
    "302": {"name": "Emergency Driving", "category": "Use of Force & Weapons"},
    "303": {"name": "Use of Deadly Force", "category": "Use of Force & Weapons"},
    "303A": {"name": "Use of Less Lethal Force", "category": "Use of Force & Weapons"},
    "303B": {"name": "Use of Less Lethal Force – Conducted Electrical Weapon (TASER)", "category": "Use of Force & Weapons"},
    "303C": {"name": "Patrol Rifles", "category": "Use of Force & Weapons"},
    "303D": {"name": "Use of Less Lethal Force (40 mm Direct Impact Launcher)", "category": "Use of Force & Weapons"},
    "304": {"name": "Use Of Non-Lethal Force", "category": "Use of Force & Weapons"},

    # Awards, Uniforms & Equipment
    "305": {"name": "Awards", "category": "Awards, Uniforms & Equipment"},
    "306": {"name": "Uniforms and Equipment", "category": "Awards, Uniforms & Equipment"},
    "306A": {"name": "Display of Badges and I.D. Cards", "category": "Awards, Uniforms & Equipment"},

    # Records and Documentation
    "322": {"name": "Department Property", "category": "Records and Documentation"},
    "322A": {"name": "Retention And Destruction Of Records And Materials", "category": "Records and Documentation"},
    "323": {"name": "Field Interaction/Observation/Encounter Report (FIOE Report)", "category": "Records and Documentation"},
    "331": {"name": "Digital Images Collection, Transfer, And Archive Procedures (D.I.C.T.A.)", "category": "Records and Documentation"},

    # Evidence and Property Handling
    "307": {"name": "Security of Criminal Offender Record Information (CORI) And The Public Record Law (PRL)", "category": "Evidence and Property Handling"},
    "308": {"name": "Crime Stoppers Program", "category": "Evidence and Property Handling"},
    "309": {"name": "Procedures For Handling Physical Evidence And Other Property Coming Into Police Custody", "category": "Evidence and Property Handling"},
    "309A": {"name": "Handling and Disposition of Seized Money", "category": "Evidence and Property Handling"},
    "310": {"name": "Safeguarding, Disposition And Destruction Of Drugs Under The Controlled Substances Law", "category": "Evidence and Property Handling"},
    "311": {"name": "Procedures For Handling Firearms Evidence", "category": "Evidence and Property Handling"},
    "312": {"name": "Crime Laboratory - Evidence And Crime Scenes", "category": "Evidence and Property Handling"},
    "313": {"name": "Procedures For Identification Unit", "category": "Evidence and Property Handling"},
    "330": {"name": "Procedures For Collection And Preservation Of Eyewitness Identification Evidence", "category": "Evidence and Property Handling"},
    "332": {"name": "Suspect Interrogations - Documentation", "category": "Evidence and Property Handling"},

    # Arrest, Detention, and Custody Procedures
    "318": {"name": "Prisoners", "category": "Arrest, Detention, and Custody Procedures"},
    "318A": {"name": "Care And Treatment Of Persons In Protective Custody", "category": "Arrest, Detention, and Custody Procedures"},
    "318B": {"name": "Procedures For Handling Arrested Juveniles And Use Of The Juvenile Detention Facility", "category": "Arrest, Detention, and Custody Procedures"},
    "318C": {"name": "Care And Custody Of Female Prisoners", "category": "Arrest, Detention, and Custody Procedures"},
    "318D": {"name": "Strip Search, Visual Body Cavity Search, And Body Cavity Search Procedures", "category": "Arrest, Detention, and Custody Procedures"},
    "318E": {"name": "Fugitive From Justice – Procedures", "category": "Arrest, Detention, and Custody Procedures"},

    # Court and Judicial Procedures
    "320": {"name": "Courts", "category": "Court and Judicial Procedures"},
    "320A": {"name": "Court Overtime Pay", "category": "Court and Judicial Procedures"},
    "320B": {"name": "The Application For Complaint Form", "category": "Court and Judicial Procedures"},
    "321": {"name": "Bail And Bail Commissioners", "category": "Court and Judicial Procedures"},

    # Dispatch, Communication & Reporting
    "314": {"name": "Traffic Enforcement", "category": "Dispatch, Communication & Reporting"},
    "316": {"name": "Department Motor Vehicle Accidents", "category": "Dispatch, Communication & Reporting"},
    "317": {"name": "Missing Children And Persons", "category": "Dispatch, Communication & Reporting"},
    "324": {"name": "Call Intake Handling Procedures For Enhanced 9-1-1 And Computer Aided Dispatch", "category": "Dispatch, Communication & Reporting"},
    "324A": {"name": "Two-Way Radio And Mobile Data Terminal Procedures", "category": "Dispatch, Communication & Reporting"},
    "324B": {"name": "Mobile Audio/Video System (MAVS)", "category": "Dispatch, Communication & Reporting"},

    # Special Protective and Enforcement Procedures
    "315": {"name": "Handcuffs", "category": "Special Protective and Enforcement Procedures"},
    "325": {"name": "Paid Details", "category": "Special Protective and Enforcement Procedures"},
    "326": {"name": "Licensed Premises Inspection/Paid Details", "category": "Special Protective and Enforcement Procedures"},
    "326A": {"name": "Liquor Enforcement Operations (“Stings”)", "category": "Special Protective and Enforcement Procedures"},
    "327": {"name": "Protection Of Abused Persons", "category": "Special Protective and Enforcement Procedures"},
    "327A": {"name": "Domestic Violence Situations Involving Department Employees", "category": "Special Protective and Enforcement Procedures"},
    "327B": {"name": "Protection Of Abused Elders, Persons With Disabilities, And Patients", "category": "Special Protective and Enforcement Procedures"},
    "328": {"name": "Mutual Aid", "category": "Special Protective and Enforcement Procedures"},
    "329": {"name": "Stolen Auto, Moped, Scooter and Motorized Bicycle Reporting Procedures", "category": "Special Protective and Enforcement Procedures"},
    "333": {"name": "Confidential Informant Procedures", "category": "Special Protective and Enforcement Procedures"},
    "334": {"name": "Search Warrant Application And Execution", "category": "Special Protective and Enforcement Procedures"},
    "335": {"name": "Gang Assessment Database", "category": "Special Protective and Enforcement Procedures"},
    "336": {"name": "U and T Visa Certification Procedures", "category": "Special Protective and Enforcement Procedures"},

    # Licensing & Regulatory Functions
    "400": {"name": "Special Officers", "category": "Licensing & Regulatory Functions"},
    "400A": {"name": "Special Officers - City of Boston or Boston Housing Authority", "category": "Licensing & Regulatory Functions"},
    "400C": {"name": "Constables", "category": "Licensing & Regulatory Functions"},
    "401": {"name": "Hawkers and Peddlers", "category": "Licensing & Regulatory Functions"},
    "402": {"name": "Pawnbrokers", "category": "Licensing & Regulatory Functions"},
    "403": {"name": "Hackney Carriage Rules And Regulations", "category": "Licensing & Regulatory Functions"},
    "404": {"name": "Sight-Seeing Automobile Rules", "category": "Licensing & Regulatory Functions"},

    # Technology & Devices
    "405": {"name": "Body Worn Camera Policy", "category": "Technology & Devices"},
    "406": {"name": "Mobile Device Policy", "category": "Technology & Devices"},
    "407": {"name": "Unmanned Aircraft Systems Policy", "category": "Technology & Devices"},
    "407a": {"name": "Unmanned Aircraft Systems Response Policy", "category": "Technology & Devices"}
}


def main():
    generate_data_store()


def generate_data_store():
    documents = load_documents()
    chunks = split_text(documents)
    save_to_chroma(chunks)


def load_documents():
    """Reads markdown files and converts them to documents."""
    loader = DirectoryLoader(DATA_PATH, glob="*.md")
    documents = loader.load()
    return documents


def split_text(documents: list[Document]):
    """Splits documents into chunks by sections and adds metadata."""
    all_chunks = []
    section_pattern = re.compile(r'(Sec\..*?)(?=Sec\.|$)', re.DOTALL | re.IGNORECASE)

    for doc in documents:
        rule_number = extract_rule_number(doc.metadata['source'])
        rule_info = RULES.get(
            rule_number, {"name": "Unknown Rule", "category": "Unknown Category"})
        rule_name = rule_info["name"]
        rule_category = rule_info["category"]

        sections = section_pattern.split(doc.page_content)
        sections = [item for item in sections if item != '']

        for section in sections:
            chunk = Document(
                page_content=rule_name+"\n"+section,
                metadata={
                    'rule_number': rule_number,
                    'rule_name': rule_name,
                    'rule_category': rule_category,
                    'source': doc.metadata['source']
                }
            )
            all_chunks.append(chunk)

    print(f"Split {len(documents)} documents into {len(all_chunks)} chunks.")
    return all_chunks


def extract_rule_number(source_path):
    """Extracts the rule number from the source file name."""
    filename = os.path.basename(source_path)
    match = re.search(r'rule_(\d+[A-Za-z]*)\.md', filename, re.IGNORECASE)
    if match:
        return match.group(1)
    return "Unknown"

def save_to_chroma(chunks: list[Document], rebuild_db=True):
    """Saves chunks to Chroma DB, deletes existing DB if reconstruction is necessary."""
    if os.path.exists(CHROMA_PATH) and rebuild_db:
        shutil.rmtree(CHROMA_PATH)

    db = Chroma.from_documents(
        chunks, OpenAIEmbeddings(openai_api_key=openai.api_key), persist_directory=CHROMA_PATH
    )
    print(f"Saved {len(chunks)} chunks to {CHROMA_PATH}.")


if __name__ == "__main__":
    main()
