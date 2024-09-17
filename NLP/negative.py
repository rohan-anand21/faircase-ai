#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Apr  6 23:18:56 2024

@author: jczs
"""

import pandas as pd
import re
from collections import Counter

# Load the data
file_path = 'combined_dataset_w_clean_names_after_spellcheck.csv'  # Update this with the actual file path
data = pd.read_csv(file_path)

# Extract descriptions
descriptions = data['Description'].dropna()

# Define an expanded list of negative words
negative_words = [
    'aggressive', 'hostile', 'suspicious', 'uncooperative', 'threatening', 
    'belligerent', 'disrespectful', 'noncompliant', 'irate', 'confrontational',
    'unruly', 'defiant', 'volatile', 'combative', 'erratic'
]

# Define your demographic categories
demographic_keywords = {
    'race': ['white', 'black', 'asian', 'hispanic', 'latino', 'african american'],
    'gender': ['male', 'female', 'man', 'woman', 'boy', 'girl'],
    'age': ['adult', 'minor', 'teenager', 'youth', 'elderly', 'child']
}

# Function to find words in descriptions and count them
def count_words(text, words):
    text = text.lower()
    word_counts = {word: text.count(word) for word in words}
    return Counter(word_counts)

# Aggregate counts for negative words
negative_counts = Counter()
for description in descriptions:
    negative_counts += count_words(description, negative_words)

# Aggregate counts for demographic references
demographic_counts = {category: Counter() for category in demographic_keywords}
for description in descriptions:
    for category, keywords in demographic_keywords.items():
        demographic_counts[category] += count_words(description, keywords)

# Calculate the proportion of negative descriptions for each demographic group
# Calculate the proportion of negative descriptions for each demographic group
proportional_analysis = {}
for category, keywords in demographic_keywords.items():
    for keyword in keywords:
        # Count the total number of descriptions mentioning the keyword
        total_descriptions_with_keyword = sum(keyword in desc.lower() for desc in descriptions)
        # Count the number of descriptions with both the keyword and any of the negative words
        negative_descriptions_with_keyword = sum(any(neg_word in desc.lower() for neg_word in negative_words) and keyword in desc.lower() for desc in descriptions)
        
        if total_descriptions_with_keyword > 0:  # Avoid division by zero
            proportion = (negative_descriptions_with_keyword / total_descriptions_with_keyword) * 100
            proportional_analysis[f"{category} - {keyword}"] = proportion

# Display the proportional analysis results
for key, value in proportional_analysis.items():
    print(f"{key}: {value:.2f}%")
