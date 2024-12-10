from generate_assesments import convert_to_df, save_df_to_csv, generate_ai_assesment_df
import pandas as pd
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import threading

load_dotenv()


def send_email_with_attachment(to_email, subject, body, file_path, file_name):
    """Send an email with an attachment asynchronously."""
    try:
        from_email = "faircaseai@gmail.com"
        from_password = "ntto yafk upnk jrus"

        # Set up the MIME
        msg = MIMEMultipart()
        msg['From'] = from_email
        msg['To'] = to_email
        msg['Subject'] = subject

        # Body of the email
        msg.attach(MIMEText(body, 'plain'))

        # Attachment
        attachment = open(file_path, "rb")
        part = MIMEBase('application', 'octet-stream')
        part.set_payload(attachment.read())
        encoders.encode_base64(part)
        part.add_header('Content-Disposition',
                        f"attachment; filename={file_name}")
        msg.attach(part)
        attachment.close()

        # Connect to server and send email
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(from_email, from_password)
            server.send_message(msg)
        print(f"Email sent successfully to {to_email}")
    except Exception as e:
        print(f"Failed to send email to {to_email}: {str(e)}")

    # Run the email task in a separate thread


def process_complaints(input_csv: str, output_csv: str, email=None, use_large_model=False) -> str:
    """
    Processes the complaints and saves the results.

    Args:
        input_csv (str): Path to the input CSV file.
        output_csv (str): Path to save the results.

    Returns:
        str: Path to the saved output.
    """
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if use_large_model:
        large_model = ChatOpenAI(model_name="o1-preview",
                           openai_api_key=openai_api_key)
    else:
        large_model = ChatOpenAI(model_name='o1-mini',
                                openai_api_key=openai_api_key)
    mini_model = ChatOpenAI(model_name='gpt-4o-mini', temperature=0,
                            openai_api_key=openai_api_key)
    
    input_df = convert_to_df(input_csv)
    result_df = generate_ai_assesment_df(input_df, large_model, mini_model)
    
    # Save the processed results
    result_df.to_csv(output_csv, index=False)
    if email:
        send_email_with_attachment(
            to_email=email,
            subject="Your Processed Complaints File",
            body="Please find the processed complaints file attached.",
            file_path=output_csv,
            file_name="processed_file.csv"
        )

    return output_csv
