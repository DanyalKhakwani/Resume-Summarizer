import os
from dotenv import load_dotenv
from openai import OpenAI
from pypdf import PdfReader  
from jd import jd  
import json
import pandas as pd

# Load environment variables in a file called .env

load_dotenv(override=True)
api_key = os.getenv('OPENAI_API_KEY')

# Check the key

if not api_key:
    print("No API key was found - please head over to the troubleshooting notebook in this folder to identify & fix!")
elif not api_key.startswith("sk-proj-"):
    print("An API key was found, but it doesn't start sk-proj-; please check you're using the right key - see troubleshooting notebook")
elif api_key.strip() != api_key:
    print("An API key was found, but it looks like it might have space or tab characters at the start or end - please remove them - see troubleshooting notebook")
else:
    print("API key found and looks good so far!")


file_path = "Danyal Jamal Khakwani-Resume.pdf"

def extract_text_from_pdf(file_path):
    """
    Extracts all text from a text-based PDF resume.
    Returns a single string.
    """
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text.strip()

text = extract_text_from_pdf(file_path)
#print(text)


system_prompt = """
You are an ATS (Applicant Tracking System).

You will:
1. Extract structured information from the resume.
2. Compare the resume with the provided Job Description (JD).
3. Provide 2-3 concise bullet points explaining alignment with the JD.

You MUST return output strictly in valid JSON format like:

{
    "name": "",
    "email": "",
    "phone": "",
    "address": "",
    "linkedin": "",
    "github": "",
    "alignment_points": []
}
"""


def make_messages(text):
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"""
        Job Description: {jd}
        Resume: {text}
        """}
    ]
    return messages


messages = make_messages(text)
#print(messages)



openai_client = OpenAI()
response = openai_client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages
)
#print(response.choices[0].message.content)

def parse_json_response(response):
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        print("Error: Invalid JSON response from AI")
        return None

parsed_response = parse_json_response(response.choices[0].message.content)

df = pd.DataFrame([parsed_response])


df.to_csv("resume_analysis.csv", index=False)


