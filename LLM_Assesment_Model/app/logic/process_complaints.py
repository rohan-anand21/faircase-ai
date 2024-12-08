from generate_assesments import convert_to_df, save_df_to_csv, generate_ai_assesment_df
import pandas as pd
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()


def process_complaints(input_csv: str, output_csv: str) -> str:
    """
    Processes the complaints and saves the results.

    Args:
        input_csv (str): Path to the input CSV file.
        output_csv (str): Path to save the results.

    Returns:
        str: Path to the saved output.
    """
    openai_api_key = os.getenv("OPENAI_API_KEY")
    large_model = ChatOpenAI(model_name="o1-preview",
                             openai_api_key=openai_api_key)
    mini_model = ChatOpenAI(model_name='gpt-4o-mini', temperature=0,
                            openai_api_key=openai_api_key)
    
    input_df = convert_to_df(input_csv)
    result_df = generate_ai_assesment_df(input_df, large_model, mini_model)
    
    # Save the processed results
    result_df.to_csv(output_csv, index=False)
    return output_csv
