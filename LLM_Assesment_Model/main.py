from fastapi import FastAPI, File, UploadFile, Form
from app.logic.process_complaints import process_complaints, send_email_with_attachment
from fastapi.responses import FileResponse
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import threading
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os



# Initialize the FastAPI app
app = FastAPI(
    title="Complaint Assessment API",
    version="1.0",
    description="API for assessing police complaints using AI",
)


@app.post("/process_complaints")
async def process_file(file: UploadFile = File(...), email: str = Form(None), use_large_model: bool = Form(False)):
    """
    Handles file uploads for processing complaints and optionally sends the processed CSV to the user's email.
    """
    print(f"Received file: {file.filename}")

    # Save the uploaded file to a temporary location
    input_csv = f"/tmp/{file.filename}"
    with open(input_csv, "wb") as f:
        f.write(await file.read())  # Use await because UploadFile is async

    # Define the output path
    output_csv = f"/tmp/processed_{file.filename}"

    # Process the uploaded file
    process_complaints(input_csv, output_csv, use_large_model=use_large_model)

    # If email is provided, send the processed file asynchronously
    if email:
        send_email_with_attachment(
            to_email=email,
            subject="FairCase A.I - Your Processed Complaints File",
            body="Please find the processed complaints file attached.",
            file_path=output_csv,
            file_name=f"processed_{file.filename}"
        )

    # Return the processed file as a downloadable response
    return FileResponse(
        path=output_csv,
        filename=f"processed_{file.filename}",
        media_type="application/octet-stream"
    )


app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/bias", response_class=HTMLResponse)
def serve_bias_page():
    """
    Serves the AI Bias Guide page.
    """
    with open("app/static/bias.html", "r", encoding="utf-8") as file:
        content = file.read()
    return HTMLResponse(content=content)

@app.get("/")
def read_root():
    return FileResponse("app/static/index.html")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
