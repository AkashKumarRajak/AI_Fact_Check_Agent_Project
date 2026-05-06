
# AI Fact Check Agent (https://aifactcheckagentproject-82nszqbtgavbjfnwtu327w.streamlit.app/)

A deployed AI-powered fact-checking web application that:
- Extracts claims from uploaded PDFs
- Searches live web sources
- Verifies claims
- Flags claims as Verified, Inaccurate, or False

## Tech Stack
- Streamlit
- Sentence Transformers
- DuckDuckGo Search
- PDFPlumber
- Pandas

## Features
✅ PDF Upload  
✅ Automated Claim Extraction  
✅ Live Web Verification  
✅ Similarity-Based Fact Matching  
✅ Downloadable Report  

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deployment

Deploy easily using:
- Streamlit Cloud
- Render
- Hugging Face Spaces

## Suggested Demo Flow
1. Upload a PDF containing statistics
2. System extracts factual claims
3. Web search validates claims
4. Dashboard displays results

Prepared by Akash Kumar Rajak
Delhi Technological University (DTU)
