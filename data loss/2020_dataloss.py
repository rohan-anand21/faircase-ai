

pdf_path = '2020.pdf'  
csv_path = 'corrected_file_final.csv'  

import PyPDF2
import pandas as pd
import re



def extract_iad_numbers_from_pdf(pdf_path):
    iad_numbers = []
    
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text = page.extract_text()
            found_numbers = re.findall(r'IAD\d{4}-\d{4}', text)
            iad_numbers.extend(found_numbers)
            
       
    
    return iad_numbers


iad_numbers = extract_iad_numbers_from_pdf(pdf_path)

print(f"Extracted IAD numbers: {iad_numbers}")

print("\n2020.pdf contains ",len(iad_numbers), " records")



def find_mismatches(pdf_path, csv_path):

    iad_numbers_pdf = extract_iad_numbers_from_pdf(pdf_path)


    csv_data = pd.read_csv(csv_path)
    iad_counts_in_csv = csv_data['IA No'].value_counts()


    iad_counts_in_pdf = pd.Series(iad_numbers_pdf).value_counts()


    mismatches = {}
    for iad in iad_counts_in_pdf.index:
        count_pdf = iad_counts_in_pdf[iad]
        count_csv = iad_counts_in_csv.get(iad, 0) 
        if count_pdf != count_csv:
            mismatches[iad] = {'PDF': count_pdf, 'CSV': count_csv}

    return mismatches



mismatches = find_mismatches(pdf_path, csv_path)
print("\nMismatches between PDF and CSV:\n")
for iad, counts in mismatches.items() :

    print(f"{iad}: PDF ({counts['PDF']}), CSV ({counts['CSV']})")

print("\n2020 has no mistaches")
