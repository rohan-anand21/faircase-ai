import pandas as pd
import numpy as np
df = pd.read_csv(r'peopleAllegations.csv')
print(df.columns)


### COMBINE ALLEGATION TYPES THAT ARE FUNCTIONALLY IDENTICAL
def replace_phrases(df, column, replacements):
    df[column] = df[column].replace(replacements, regex = True)

replacements = {
    'NegDuty/Unreasonable Judge': 'Neglect of Duty/Unreasonable Judgment',
    'Neg.Duty/Unreasonable Judge': 'Neglect of Duty/Unreasonable Judgment',
    'NegDuty/Unreasonable Judge Bias': 'Neglect of Duty/Unreasonable Judgment',
    'iNegDuty/Unreasonable Judge': 'Neglect of Duty/Unreasonable Judgment',
    'iNeglect of Duty/Unreasonable Judgment': 'Neglect of Duty/Unreasonable Judgment',
    'Negelct of Duty': 'Neglect of Duty/Unreasonable Judgment',
    'Neglect of Duty': 'Neglect of Duty/Unreasonable Judgment',
    'Neglect of Duty/Unreasonable Judgement': 'Neglect of Duty/Unreasonable Judgment',
    'Unreasonable Judgment Bias': 'Neglect of Duty/Unreasonable Judgment',
    'Officer unable to report for duty': 'Neglect of Duty/Unreasonable Judgment',
    'NegDuty/Unreasonable Judge/Unreasonable Judgement': 'Neglect of Duty/Unreasonable Judgment',
    'Neglect of Duty/Unreasonable Judgment/Unreasonable Judgement': 'Neglect of Duty/Unreasonable Judgment',

    'Knowingly entering inaccurate false or improper information': 'Untruthfulness in Department Report',
    'Department Reports-Truthfulness': 'Untruthfulness in Department Report',
    'Department Reports-Inacurrate Reporting': 'Untruthfulness in Department Report',
    'Untruthfulness in Department Reports': 'Untruthfulness in Department Report',
    'Untruthfulness': 'Untruthfulness in Department Report',
    'Untruthfulness in Department Report in Department Report': 'Untruthfulness in Department Report',
    'Improper Statements': 'Untruthfulness in Department Report',
    'Failing to submit reports in timely manner': 'Untruthfulness in Department Report',
   
    'nRespectful Treatment': 'Respectful Treatment',

    'Alcohol In Police Facility': 'Alcohol in Police Facility',
    'Rule 102 Sec. 14 - Use of Alcohol off Duty': 'Alcohol off Duty',
    'Alcohol On Duty': 'Alcohol on Duty', 

    'Rule 102 Sec. 35 - Conformance to Laws': 'Conformance to Laws', 
    'Rule 102 Sec. 3 - Conduct': 'Conduct Unbecoming',
    'Investigation of Use Of Force': 'Use of Force',   
}


### DEFINE OUR BINS
categories = {
    'Use of Force/Violating Bodily Autonomy': ['Use of Force', 'Investigation of Use Of Force', 'Search Suspect after Handcuffing', 'Strip Search and or Visual Body Cavity Search', 'Reporting Firearms Dishcarge', 'Securing and Maintenance of Firearm', 'Permissible Weapons and Ammunition'],
    'Substance Abuse and Alcohol Violations' : ['Drug Test', 'Substance Abuse Policy', 'Alcohol on Duty', 'Alcohol off Duty', 'Alcohol in Police Facility', 'Under the Influence', 'Tobacco on Duty', 'Prohibited Conduct', 'Controlled Substances', 'Controlled Substance Notification', 'Alcohol In Police Facility',
 'Alcohol On Duty', 'Rule 102 Sec. 14 - Use of Alcohol off Duty', 'Tabacco on Duty'],
    'Victimless Misconduct' : ['Paid Details', 'Detail Cards', 'Paid Detail Assignment', 'Paid Detail Authorized Vendor','Uniforms And Equipment', 'Uniform & Equipment-Care & Maintenance', 'Handcuffs', 'Uniform & Equipment - Shoes', 'Uniform & Equipment - Trousers',  'Failure to Notify Supervisor when leaving their assigned post', 'Acceptance of Details', 'Failure to be Knowledgeable & Informed', 'Reporting for Duty', 'Change of Address Notification Violation', 'Residency', 'Special Order 99-48 Dept E-Mail and Computer Use',  'CJIS Access', 'Courts - Failure to appear when summonsed', 'Information DeP.O. Members May Not Release', 'Courts',  'Canon Seven',  'Paid Details', 'Detail Cards', 'Paid Detail Assignment', 'Paid Detail Authorized Vendor', '', 'Sleeping On Duty', 'Paid Details Fitness for Duty', 'Authorized Details', 'Leaves of Absence', 'Directives & Orders', 'Uniform Specifications', 'Sleeping On Duty', 'Mutual Protection', 'Sick Leave', 'Radio Procedures', 'P.O. Notifying Operations', 'Accountability', 'Statement of Opinion', 'Request for Interviews',  'Domestic Situations Involving DeP.O. Employees', 'Area Commanders',  'Failing to submit reports in timely manner',  'Employment w/out Permission',  'Officer unable to report for duty', 'Completion of FIOE Report', 'F.I.O Reports','Department Motor Vehicle Accidents Notifications', 'Off Duty Employment w/out Permission'],
    'Biased Policing' : ['Respectful Treatment Bias', 'BIAS-Free Policing Policy', 'Sexual Harassment - Supervisor Responsibilities', 'Sexual Harassment - Unlawful Conduct/Harassment', 'BIAS-Free Policing Policy', 'Neg.Duty/Unreasonable Judge Bias', 'Canon Eight' , 'Unreasonable Judgment Bias'],
    'Ambiguous Victim' : ['i', 'Violations of Rules & Procedures', 'Conformance to Laws', 'Directives/Orders', 'Emergency Driving', 'Police Service', 'Situations Involving Family & Friends', 'Abuse of Discretion', 'Situations Involving Family & Frien', 'CORI Procedures', 'Cori Violation', 'CORI Access', 'Personal Business', 'Situations Involving Family Members', 'Residence and Telephone', 'Duty Supervisor', 'Permissible Weapons & Ammunition',  'Rule 102 Sec. 3 - Conduct', 'Rule 102 Sec. 35 - Conformance to Laws','Dept. Motor Vehicle Accidents', 'Criminal Complaints', 'Emergency Driving Weather & Environmental Conditions', 'Emergency Driving Weather & Enviornmental Conditions', 'Dept. Motor Vehicle Accidents', 'Association with Criminals','Off Duty', 'Situations Involving Off-Duty Boston P.O.s'],
    'Second Party Misconduct' : ['Booking Procedures', 'Conduct Unbecoming', 'Neglect of Duty/Unreasonable Judgment',  'Abuse of Process', 'Manner of Recording Complaints', 'Harassment Policy - Retaliation', 'Harassment Policy - Confidentiality', 'Harassment Policy', 'Respectful Treatment', 'Hostile Work Environment',  'iNegDuty/Unreasonable Judge', 'nRespectful Treatment', 'Neg.Duty/Unreasonable Judge',  'NegDuty/Unreasonable Judge',  'Negelct of Duty',  'Neglect of Duty/Unreasonable Judgement', 'Prisoners/Booking Procedures', 'Prisoners - Cell Inspection', 'Prisoner Inspection', 'Prisoner - Sickness or Injury', 'Body Worn Camera Policy - Categorization', 'Prisoners', 'Booking Procedures',  'Safeguarding Non-Evidence Property', 'Release of Property in Police Custody', 'Handling & Disposistion of Seized Money', 'Evidence & Found Property'],
    'Untruthfulness' : ['Untruthfulness', 'Untruthfulness in Department Reports' 'Improper Statements',  'Knowingly entering inaccurate false or improper information',  'Department Reports-Inaccurate Reporting', 'Department Reports-Truthfulness', 'Untruthfulness in Department Report'],
    'ID / Body Camera' : ['Body Worn Policy - Activation & Incidents of Use', 'BWC Activation & Incidents of Use', 'Self Identification', 'Display of Identification','Special Order 16-023 Section 2.5 BWC Notice of Recording']
}

#DROP UNNAMED COLUMN AND EXPORT
df = df.drop("Unnamed: 15",axis=1)
new = {}
def find_key(dictionary, value):
    for key, values_list in dictionary.items():
        if value in values_list:
            return key
    return None  # Return None if value is not found in any list
for col in df.columns:
    if col != "Person":
        if col in replacements:
            semiClean = replacements[col]
        else:
            semiClean = col

        binned = find_key(categories,semiClean)
        if binned == None:
            print(semiClean + " IS NONE")
        if binned not in new:
            new[binned] = df[col].to_numpy()
        else:
            new[binned] = new[binned] + df[col].to_numpy()

binsPeopleAllegations = pd.DataFrame.from_dict(new)
binsPeopleAllegations = pd.concat([df["Person"],binsPeopleAllegations],axis=1)
binsPeopleAllegations.to_csv("binsPeopleAllegations.csv", index=False)
    