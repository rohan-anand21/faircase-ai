# Project: FairCase AI

## Overview
FairCase AI is an innovative tool designed to evaluate complaints against police officers using AI-driven assessments. By leveraging advanced language models and established police department rules, the system ensures unbiased analysis of misconduct allegations. With ChromaDB for document retrieval and LangChain for structured queries, FairCase AI provides reliable, data-driven recommendations for disciplinary actions.

For additional details about project objectives and methodologies, please explore the relevant files in this repository or contact the team.

---

## Repository Organization

### Top-Level Structure
- **`generate_assessments.py`**: Functions to process complaints and generate assessments.
- **`process_complaints.py`**: Workflow for AI analysis and email reporting.
- **`load_db.py`**: Prepares and loads rulebooks into ChromaDB.
- **`main.py`**: Implements the FastAPI web interface and API endpoints.
- **`requirements.txt`**: Python dependencies.
- **`generate_test_input.ipynb`**: Jupyter notebook for testing and simulating inputs.
- **`static/`**: Static assets and HTML files for the web interface.
  - **`bias.html`**: Webpage for the AI Bias Guide.
  - **`index.html`**: Main landing page for the web interface.

### Folders
- **`app/`**: Core logic and processing scripts.
  - **`logic/`**: Python scripts for complaint processing and email integration.
- **`chromadb/`**: Stores the Chroma database files for document retrieval.
- **`raw_db_data/`**: Raw markdown files for building the rule database.
- **`img/`**: Images for documentation or UI.

### Key Scripts
#### 1. `process_complaints.py`
- **Purpose**: Automates complaint processing using AI models and sends results via email.
- **Key Functions**:
  - `process_complaints(input_csv, output_csv, email=None, use_large_model=False)`: Processes complaints and generates outputs.
  - `send_email_with_attachment`: Sends processed files as email attachments.

#### 2. `generate_assessments.py`
- **Purpose**: Converts complaint data into actionable insights using LangChain and ChromaDB.
- **Key Features**:
  - Retrieves relevant rules from ChromaDB based on complaints.
  - Generates structured recommendations using a custom LLM prompt.

#### 3. `load_db.py`
- **Purpose**: Prepares and loads rules from markdown documents into ChromaDB.
- **Key Features**:
  - Splits documents into sections.
  - Adds metadata for improved document search and retrieval.

#### 4. `main.py`
- **Purpose**: Runs the FastAPI application and exposes endpoints for complaint assessment.
- **API Endpoints**:
  - `/process_complaints`: Upload complaints and retrieve AI assessments.
  - `/bias`: Displays the AI Bias Guide.

---

## Environment Setup

### Prerequisites
- Python 3.11 or above
- Docker (optional for containerization)
- OpenAI API Key
- SMTP credentials for email notifications

### Installation Steps
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-folder>
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up environment variables in a `.env` file:
   ```env
   OPENAI_API_KEY=your-openai-api-key
   EMAIL_USERNAME=your-email@example.com
   EMAIL_PASSWORD=your-email-password
   ```
4. Run the FastAPI application:
   ```bash
   python main.py
   ```
   The app will be accessible at `http://localhost:8000`.


---

## Roadmap to the Repository

1. **Exploratory Data Analysis (EDA):**
   - Located at 'fa24/EDA'.
   - Provides initial insights into the data.
   - Each EDA notebook is its own self-contained work. Please look at markdown and code comments for detailed overview of methodology.

2. **Rule Database Setup:**
   - `raw_db_data` contains markdown files with department rules.
   - Processed and stored in `chromadb` using `load_db.py`.

3. **Complaint Processing:**
   - Core logic in `generate_assessments.py` and `process_complaints.py`.

4. **Web Interface:**
   - Accessible at `/` for basic functionalities.
   - `/bias` for detailed AI usage guidelines.

5. **Experimental Work:**
   - Located at 'fa24/experiments'.
   - Contained unused code that were originally going to be implemented for different aspects of the project.
   - Each experiment notebook is its own self-contained work. Please look at markdown and code comments for detailed overview of methodology.
  
6. **Future Work:**
   - Expand rule coverage.
   - Integrate bias mitigation techniques.
   - Improve model prompt
   - Get functional cleaning script, and add it as a feature in the website.




