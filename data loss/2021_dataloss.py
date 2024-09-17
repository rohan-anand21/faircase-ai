
csv_path = 'corrected_file_final.csv'  
pdf_path = '2021.pdf'  

import PyPDF2
import re

def extract_dates_from_pdf(pdf_path):
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        dates = []

        for page in reader.pages:
            text = page.extract_text()

            found_dates = re.findall(r'\d{1,2}/\d{1,2}/\d{4}', text)
            dates.extend(found_dates)

        return dates


dates = extract_dates_from_pdf(pdf_path)
print(f"Extracted dates: {dates}")


print("\n2021.pdf contains ",len(dates), " records")



import pandas as pd


def extract_dates_from_pdf(pdf_path):
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        dates = []
        
        for page in reader.pages:
            text = page.extract_text()
            found_dates = re.findall(r'\d{1,2}/\d{1,2}/\d{4}', text)
            dates.extend(found_dates)
            
        return dates

def find_date_mismatches(pdf_path, csv_path):
    dates_pdf = extract_dates_from_pdf(pdf_path)
    
    csv_data = pd.read_csv(csv_path)
    date_counts_in_csv = csv_data['Received date'].value_counts()

    dates_counts_in_pdf = pd.Series(dates_pdf).value_counts()
    
    mismatches = {}
    total_difference = 0
    for date in dates_counts_in_pdf.index:
        count_pdf = dates_counts_in_pdf[date]
        count_csv = date_counts_in_csv.get(date, 0)
        difference = abs(count_pdf - count_csv)
        if count_pdf != count_csv:
            mismatches[date] = {'PDF': count_pdf, 'CSV': count_csv, 'Difference': difference}
            total_difference += difference

    return mismatches, total_difference



date_mismatches, total_difference = find_date_mismatches(pdf_path, csv_path)
print("\nMismatches between PDF and CSV based on dates:\n")
for date, counts in date_mismatches.items():
    print(f"{date}: PDF ({counts['PDF']}), CSV ({counts['CSV']}), Difference ({counts['Difference']})")

print(f"\nTotal difference in occurrences: {total_difference}")

    
    
