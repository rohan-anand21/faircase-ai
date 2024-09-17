import pandas as pd
from spellchecker import SpellChecker

# Load data
file_path = 'combined dataset w clean names.csv'
data = pd.read_csv(file_path)

# Correcting Column Names
data.rename(columns={'Recevied date': 'Received date'}, inplace=True)

# Check for and remove duplicate rows
data.drop_duplicates(inplace=True)

# Identify missing values in critical columns
missing_values_summary = data.isnull().sum()
print(missing_values_summary)

# Apply replacements for CID codes
replacements = {
    r'\(cid:415\)': 'ti',
    r'\(cid:425\)': 'tt',
    r'\(cid:414\)': 'tf',
    r'\(cid:427\)': 'tti',
    r'\(cid:332\)': 'ft',
}

for pattern, replacement in replacements.items():
    data['Description'] = data['Description'].str.replace(pattern, replacement, regex=True)

# Spell check
spell = SpellChecker()

def spell_check_description(description):
    if pd.isnull(description):
        return description  # Return NaN as is without modification
    words = description.split()
    misspelled = spell.unknown(words)
    corrected_words = [spell.correction(word) if word in misspelled else word for word in words]
    corrected_words = [word if isinstance(word, str) else '' for word in corrected_words]  # Ensure all elements are strings
    return ' '.join(corrected_words)

# Apply the spell check to the 'Description' column for a sample of descriptions
sample_indices = data['Description'].dropna().sample(n=min(10, len(data)), random_state=1).index
data.loc[sample_indices, 'Description'] = data.loc[sample_indices, 'Description'].apply(spell_check_description)

# Print corrected descriptions
for idx in sample_indices:
    print(f"Corrected: {data.loc[idx, 'Description']}\n")

# Export function
def export_data_to_csv(dataframe, output_path):
    dataframe.to_csv(output_path, index=False)
    print(f"Data exported successfully to {output_path}")

# Export data to CSV
export_data_to_csv(data, 'updated_dataset.csv')
