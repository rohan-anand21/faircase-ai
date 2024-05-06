#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Mar 17 19:45:15 2024

@author: jczs
"""

import pandas as pd
from spellchecker import SpellChecker
import time


file = 'updated_dataset.csv' 
data = pd.read_csv(file)
spell = SpellChecker()

unrecognized_words = {}


'''def load_corrections(file_path):
    corrections = {}
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            parts = line.strip().split(':')
            if len(parts) == 2:
                misspelled, correction = parts[0].strip(), parts[1].strip()
                # Remove extra quotes if they are part of the text
                misspelled = misspelled.strip("'\"")
                correction = correction.strip("'\"")
                corrections[misspelled] = correction
    return corrections

corrections_file_path = 'corrections.txt' 
corrections = load_corrections(corrections_file_path)
'''
corrections = {
    'capeverdean': 'Cape Verdean',
    'hisnapic': 'Hispanic',
    'hispanic': 'Hispanic',
    'eﬃciency': 'efficiency',
    'roofdeck': 'roof deck',
    'citizens..furthermore.': 'citizens. furthermore',
    'diﬃculties': 'difficulties',
    'dorchester': 'Dorchester',
    'mcdonalds': "McDonald's",
    '"ooooouuuuhhh"...this': '"ooooouuuuhhh"...this',
    'headqua': 'headquarters',
    'unnecc': 'unnecessary',
    'oxycodone': 'Oxycodone',
    'numberfor': 'number for',
    'ravichandran': 'Ravichandran',
    'caucasian': 'Caucasian',
    '"POLICE...POLICE..."':  '"POLICE...POLICE..."',
    'massmostwanted': 'Mass Most Wanted',
    'washinton': 'Washington',
    'inapprop': 'inappropriate',
    'affairsthat': 'affairs that',
    'mikaila': 'Mikaila',
    'estrella': 'Estrella',
    'voicemail': 'voicemail',
    'washburn': 'Washburn',
    'coronavirus': 'coronavirus',
    'misgender': 'misgender',
    'timeframe': 'timeframe',
    'turtleboysports': 'Turtleboy Sports',
    'jetbridge': 'jet bridge',
    'screenshots': 'screenshots',
    'instagram': 'Instagram',
    'diﬃculty': 'difficulty',
    'tribalesque': 'tribalesque',
    'chipotle': 'Chipotle',
    'recklesslessly': 'recklessly',
    'professionalism,courtesy,rudeness': 'professionalism, courtesy, rudeness',
    'elevated/threatening': 'elevated threatening',
    'lorezapam': 'lorazepam',
    '(Wed‐8‐30/Thurs.8‐31)':  '(Wed‐8‐30/Thurs.8‐31)',
    '(Wed‐8‐30/Saturday.9‐2)':  '(Wed‐8‐30/Saturday.9‐2)',
    'Beckford‐Brewington':  'Beckford‐Brewington',
    'numbeproceeded': 'number proceeded',
    'numberproceeded': 'number proceeded',
    'discrimi':  'discrimi',
    'jeckerly': 'disrespectfully',
    'parkinglot': 'parking lot',
    'situations/circumstances': 'situations and circumstances',
    'bolegrent': 'belligerent',
    'mccarthy': 'McCarthy',
    '4:38pm/4:40pm/4:41pm':  '4:38pm/4:40pm/4:41pm',
    'overheardhim': 'overhead him',
    'Mass.(telephoneemail': 'Mass.(telephoneemail',
    'operators/passengers': 'operators and passengers',
    'message/notification': 'message and notification',
    'callerwho': 'caller who',
    '(H104F)Hederman/O\'Leary':  '(H104F)Hederman/O\'Leary',
    'danger‐to‐boston‐9b776893b39': 'danger‐to‐boston‐9b776893b39',
    'https://blackstonian.org/MonicaCannonJuly9.mp4?(cid:297)clid=IwAR0wz7iOT9VWmwcKxf2nblgp3‐bDNlxO3_OExP4dAtuiKoq0bO3EDUDsPzw': 'https://blackstonian.org/MonicaCannonJuly9.mp4',
    'stalking‐them‐after‐his‐buddy‐launched‐a‐beer‐at‐them':  'stalking‐them‐after‐his‐buddy‐launched‐a‐beer‐at‐them',
    'victimcontinued': 'victim continued',
    '"GUYS""LIKE""ME"Then': 'guys like me, then',
    'windshield...Clearly': 'windshield. Clearly'
}

def correct_spelling(text, corrections, unrecognized_words):
    words = text.split()
    corrected_text = []
    total_corrections=0
    ignored=0

    for word in words:
        
        original =word
   
        if word == 'https://blackstonian.org/MonicaCannonJuly9.mp4?(cid:297)clid=IwAR0wz7iOT9VWmwcKxf2nblgp3‐bDNlxO3_OExP4dAtuiKoq0bO3EDUDsPzw':
            corrected_text.append('https://blackstonian.org/MonicaCannonJuly9.mp4')
            total_corrections+=1
         
            continue
        
        if word == 'hdbffikfl' or word == 'bhhblff' or word =='lfhhb' or word == 'hffhbf' or word == 'idflhhhhliti' or word == 'hltilti' or word == 'bidhdili' or word =='iildhdbi':
            ignored+=1
            continue

     
        if word.startswith('http') or '@' in word:
            corrected_text.append(word)
            continue

  
        if len(word) >= 17:
            if word not in corrections:
                unrecognized_words[word] = unrecognized_words.get(word, 0) + 1
                ignored+=1
            continue

      
        if word.isalpha() and word.islower() and len(word) >= 3:
            corrected_word = spell.correction(word) if spell.unknown([word]) else word
            
            if corrected_word != original :
                total_corrections+=1
            
            if corrected_word is None:
                corrected_word = original
                word=original
                

            if corrected_word == word and word in corrections:
                corrected_word = corrections[word]
                total_corrections+=1
                if corrected_word == word  :  # If still no correction, track as unrecognized
                    unrecognized_words[word] = unrecognized_words.get(word, 0) + 1
                    
            if corrected_word == word and word not in corrections and spell.correction(corrected_word) is None:
                    unrecognized_words[word] = unrecognized_words.get(word, 0) + 1
                    total_corrections+=1
                    
                    

            corrected_text.append(corrected_word)
        else:
            corrected_text.append(word)
            
        
 
   
    return ' '.join(corrected_text),total_corrections,ignored



def export_data(data, filename):
    try:
        data.to_csv(filename, index=False, encoding='utf-8')
        print(f"Data successfully exported to {filename}.")
    except Exception as e:
        print(f"Failed to export data: {e}")


if 'Description' in data.columns:
    start_time = time.time() 
    total_corrections=0
    corrections_made=0
    total_ignored=0
    ignored_made=0

    for index, description in data['Description'].items():
        if pd.notna(description):  
            corrected_description, corrections_made, ignored_made = correct_spelling(description,corrections,unrecognized_words)
            data.at[index, 'Description'] = corrected_description 
            total_corrections+=corrections_made
            total_ignored+=ignored_made
            
    end_time = time.time()  
    elapsed_time = end_time - start_time  
    print(f"Time taken: {elapsed_time} seconds")
    print(f"Total corrections made: {total_corrections}")
    print(f"Total ignored made: {total_ignored}")
    export_data(data, 'combined_dataset_w_clean_names_after_spellcheck.csv')
    print("Spelling corrections applied and saved to 'combined dataset w clean names.csv_after_spellcheck'.")

    if unrecognized_words:
        print(f"Unrecognized words: {unrecognized_words}")
else:
    print("No 'Description' column found in the CSV file.")
