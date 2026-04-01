import streamlit as st
import pandas as pd
from utils import calculate_similarity
import PyPDF2

# Function to extract text from PDF
def extract_text_from_pdf(uploaded_file):
    reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

st.title("📄 Resume–Job Matching System")

uploaded_resumes = st.file_uploader(
    "Upload Resume PDFs", type=["pdf"], accept_multiple_files=True
)

uploaded_job = st.file_uploader(
    "Upload Job Description CSV", type=["csv"]
)

if uploaded_resumes and uploaded_job:
    jobs = pd.read_csv(uploaded_job)
    job_text = jobs.loc[0, "job_description"]

    results = []

    for file in uploaded_resumes:
        resume_text = extract_text_from_pdf(file)

        score = calculate_similarity(resume_text, job_text)
        results.append((file.name, score))

    results.sort(key=lambda x: x[1], reverse=True)

    st.subheader("🔍 Matching Results")

    for name, score in results:
        st.write(f"{name} → {score}% match")