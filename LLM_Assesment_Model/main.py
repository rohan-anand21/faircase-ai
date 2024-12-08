from fastapi import FastAPI, File, UploadFile
from langserve import add_routes
from langchain_core.runnables import RunnableLambda
from app.logic.process_complaints import process_complaints
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles


# Initialize the FastAPI app
app = FastAPI(
    title="Complaint Assessment API",
    version="1.0",
    description="API for assessing police complaints using AI",
)

# Wrap your `process_complaints` logic to handle file uploads


def assessment_runnable(file: UploadFile):
    """
    Wraps `process_complaints` to handle file uploads via FastAPI.
    """
    # Save the uploaded file to a temporary location
    input_csv = f"/tmp/{file.filename}"
    with open(input_csv, "wb") as f:
        f.write(file.file.read())

    # Define the output path
    output_csv = f"/tmp/processed_{file.filename}"

    # Process the uploaded CSV file
    result_path = process_complaints(input_csv, output_csv)

    return {"message": "Processing complete!", "result_path": result_path}


# Use LangServe to add routes for the runnable
runnable = RunnableLambda(func=assessment_runnable)


@app.post("/process_complaints")
async def process_file(file: UploadFile = File(...)):
    """
    Handles file uploads for processing complaints and returns the processed CSV.
    """
    print(f"Received file: {file.filename}")
    # Save the uploaded file to a temporary location
    input_csv = f"/tmp/{file.filename}"
    with open(input_csv, "wb") as f:
        f.write(await file.read())  # Use await because UploadFile is async

    # Define the output path
    output_csv = f"/tmp/processed_{file.filename}"

    # Process the uploaded file
    process_complaints(input_csv, output_csv)

    # Return the processed file as a downloadable response
    return FileResponse(
        path=output_csv,
        filename=f"processed_{file.filename}",
        media_type="application/octet-stream"
    )
    

app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
def read_root():
    return FileResponse("app/static/index.html")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
