import streamlit as st
import pdfplumber
import pandas as pd
from tavily import TavilyClient

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="AI Fact Check Agent",
    layout="wide"
)

st.title("AI Fact Check Agent")

st.write(
    "Upload a PDF and automatically verify claims using live web data."
)

# ---------------------------------------------------
# TAVILY API
# ---------------------------------------------------

TAVILY_API_KEY = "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"

tavily = TavilyClient(
    api_key=TAVILY_API_KEY
)

# ---------------------------------------------------
# PDF TEXT EXTRACTION
# ---------------------------------------------------

def extract_text_from_pdf(uploaded_file):

    full_text = ""

    with pdfplumber.open(uploaded_file) as pdf:

        for page in pdf.pages:

            text = page.extract_text()

            if text:
                full_text += text + "\n"

    return full_text

# ---------------------------------------------------
# CLAIM EXTRACTION
# ---------------------------------------------------

def extract_claims(text):

    lines = text.split("\n")

    claims = []

    for line in lines:

        line = line.strip()

        if any(char.isdigit() for char in line):

            if len(line) > 15:

                claims.append(line)

    return list(set(claims))

# ---------------------------------------------------
# SEARCH + VERIFY
# ---------------------------------------------------

def verify_claim(claim):

    try:

        response = tavily.search(
            query=claim,
            search_depth="advanced",
            max_results=3
        )

        results = response.get("results", [])

        if len(results) == 0:

            return (
                "False",
                "No evidence found."
            )

        first_result = results[0]

        title = first_result.get("title", "")
        content = first_result.get("content", "")

        evidence = (
            title + " | " + content[:250]
        )

        content_lower = content.lower()
        claim_lower = claim.lower()

        # Simple verification logic
        matched_words = 0

        for word in claim_lower.split():

            if word in content_lower:
                matched_words += 1

        score = matched_words / max(len(claim_lower.split()), 1)

        if score > 0.50:

            status = "Verified"

        elif score > 0.25:

            status = "Inaccurate"

        else:

            status = "False"

        return (
            status,
            evidence
        )

    except Exception as e:

        return (
            "Error",
            str(e)
        )

# ---------------------------------------------------
# FILE UPLOADER
# ---------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

# ---------------------------------------------------
# PROCESS FILE
# ---------------------------------------------------

if uploaded_file:

    with st.spinner("Extracting claims..."):

        text = extract_text_from_pdf(
            uploaded_file
        )

        claims = extract_claims(text)

    st.subheader("Extracted Claims")

    st.write(
        f"Total Claims Found: {len(claims)}"
    )

    results_data = []

    progress = st.progress(0)

    for index, claim in enumerate(claims):

        status, evidence = verify_claim(claim)

        results_data.append({
            "Claim": claim,
            "Status": status,
            "Evidence": evidence
        })

        progress.progress(
            (index + 1) / len(claims)
        )

    df = pd.DataFrame(results_data)

    # ---------------------------------------------------
    # SHOW RESULTS
    # ---------------------------------------------------

    st.subheader("Verification Results")

    st.dataframe(
        df,
        use_container_width=True
    )

    # ---------------------------------------------------
    # DOWNLOAD CSV
    # ---------------------------------------------------

    csv = df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "Download Results CSV",
        csv,
        "fact_check_results.csv",
        "text/csv"
    )

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.markdown("---")

st.caption(
    "Prepared by Akash Kumar Rajak | Delhi Technological University (DTU)"
)