# Resume–JD Analyzer

**Automated Resume Parsing and JD Alignment using LLMs**

---

## Project Description

This project extracts structured information from resumes (PDFs) and compares them with job descriptions (JD) using a Large Language Model (LLM).  

It outputs a pandas DataFrame containing:

- Candidate details: Name, Email, Phone, Address, LinkedIn, GitHub  
- 2–3 concise bullet points explaining alignment with the job description  

This MVP demonstrates an end-to-end workflow for resume screening and job-candidate alignment.

---

## (Version 1.0)

**Date:** 15 Feb 2026

- Extracts candidate details from resume PDFs
- Compares resume with Job Description using LLM
- Returns structured JSON
- Outputs results as a pandas DataFrame

---

## 📊 Example Output

| name        | email           | phone      | linkedin        | alignment_points |
|------------|----------------|-----------|----------------|----------------|
| John Doe   | john@email.com | 123456789 | linkedin.com/j | - Python skills align with JD<br>- SQL experience relevant<br>- Machine Learning exposure |

---

## Planned Extensions 

- Replace LLM extraction of email, phone, LinkedIn with regex for reliability  
- Add alignment scoring (0–100)  
- Use embeddings for semantic similarity instead of only LLM reasoning  
- Evaluation metrics
- Batch processing of multiple resumes  
- Streamlit app  

---

## 📝 Changelog

| Date | Version | Notes |
|------|---------|----------------|
| 15 Feb 2026 | 1.0 | MVP release – basic resume extraction + JD alignment using LLM |
| … | … | Future updates will be logged here |