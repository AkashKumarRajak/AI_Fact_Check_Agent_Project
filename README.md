# AI Fact Check Agent

AI Fact Check Agent is a web-based application that automatically extracts and verifies factual claims from uploaded PDF documents using live web search.

The application identifies claims containing statistics, dates, and numerical information, then cross-checks them against online sources to classify them as:

- Verified
- Inaccurate
- False

---

## Features

- Upload PDF documents
- Automated claim extraction
- Live web-based fact verification
- Evidence retrieval
- Verification status classification
- Downloadable CSV report
- Interactive Streamlit interface

---

## Tech Stack

- Python
- Streamlit
- PDFPlumber
- Pandas
- Tavily Search API

---

## Project Structure

```bash
AI_Fact_Check_Agent/
│
├── app.py
├── requirements.txt
├── README.md
```

---

## Installation

### Clone Repository

```bash
git clone <your-github-repository-link>
cd AI_Fact_Check_Agent
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
streamlit run app.py
```

The application will run on:

```bash
http://localhost:8501
```

---

## How It Works

### 1. Upload PDF
The user uploads a PDF document containing factual information.

### 2. Claim Extraction
The system extracts statements containing:
- Numbers
- Statistics
- Dates
- Quantitative information

### 3. Web Verification
Each claim is verified using live web search through the Tavily API.

### 4. Evidence Retrieval
Relevant evidence is fetched from online sources.

### 5. Classification
Claims are classified as:
- Verified
- Inaccurate
- False

### 6. Download Results
Users can download verification results as a CSV file.

---

## Evaluation Criteria

The application is designed to detect:
- Fake statistics
- Outdated information
- Incorrect factual claims

The system is tested using trap documents containing intentionally misleading claims.

---

## Deployment

This application can be deployed using:
- Streamlit Cloud
- Render
- Hugging Face Spaces

---

## Future Improvements

- Multi-source verification
- Semantic similarity scoring
- LLM-powered reasoning
- Confidence scoring
- Better evidence ranking

---

## Author

Prepared by Akash Kumar Rajak  
Delhi Technological University (DTU)
