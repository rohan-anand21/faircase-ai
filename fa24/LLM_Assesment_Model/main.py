from fastapi import FastAPI, File, UploadFile, Form
from app.logic.process_complaints import process_complaints, send_email_with_attachment
from fastapi.responses import FileResponse
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

# Base directory of the project
BASE_DIR = Path(__file__).resolve().parent

# Initialize the FastAPI app
app = FastAPI(
    title="Complaint Assessment API",
    version="1.0",
    description="API for assessing police complaints using AI",
)

# Ensure static directory exists
STATIC_DIR = BASE_DIR / "app" / "static"
if not STATIC_DIR.exists():
    raise RuntimeError(f"Static directory '{STATIC_DIR}' does not exist.")

# Mount static files
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.post("/process_complaints")
async def process_file(
    file: UploadFile = File(...), email: str = Form(None), use_large_model: bool = Form(False)
):
    """
    Handles file uploads for processing complaints and optionally sends the processed CSV to the user's email.
    """
    print(f"Received file: {file.filename}")

    # Save the uploaded file to a temporary location
    input_csv = BASE_DIR / "tmp" / file.filename
    # Ensure the directory exists
    input_csv.parent.mkdir(parents=True, exist_ok=True)
    with open(input_csv, "wb") as f:
        f.write(await file.read())  # Use await because UploadFile is async

    # Define the output path
    output_csv = input_csv.parent / f"processed_{file.filename}"

    # Process the uploaded file
    process_complaints(str(input_csv), str(output_csv),
                       use_large_model=use_large_model)

    # If email is provided, send the processed file asynchronously
    if email:
        send_email_with_attachment(
            to_email=email,
            subject="FairCase A.I - Your Processed Complaints File",
            body="Please find the processed complaints file attached.",
            file_path=str(output_csv),
            file_name=f"processed_{file.filename}",
        )

    # Return the processed file as a downloadable response
    return FileResponse(
        path=str(output_csv),
        filename=f"processed_{file.filename}",
        media_type="application/octet-stream",
    )


@app.get("/bias", response_class=HTMLResponse)
def serve_bias_page():
    """
    Serves the AI Bias Guide page.
    """
    bias_file = STATIC_DIR / "bias.html"
    if not bias_file.exists():
        return HTMLResponse(content="Bias page not found.", status_code=404)

    with open(bias_file, "r", encoding="utf-8") as file:
        content = file.read()
    return HTMLResponse(content=content)


@app.get("/")
def read_root():
    index_file = STATIC_DIR / "index.html"
    if not index_file.exists():
        return HTMLResponse(content="Index page not found.", status_code=404)

    return FileResponse(str(index_file))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
