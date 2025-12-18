import streamlit as st
import PyPDF2
import re

# -------------------------------
# Tokenizer function (regex-based)
# -------------------------------
def tokenize(text):
    """
    Tokenize the input text into words.
    Returns a list of lowercase words (alphabetic only).
    """
    return re.findall(r'\b[a-zA-Z]+\b', text.lower())

# -------------------------------
# Hardcoded stopwords (no NLTK)
# -------------------------------
stop_words = {
    "a", "an", "the", "and", "or", "in", "on", "at", "for", "to", "of", "with",
    "is", "are", "was", "were", "be", "been", "being", "by", "as", "from", "that",
    "this", "it", "its", "but", "if", "then", "so", "such", "these", "those", "into"
}

# -------------------------------
# Load skills list
# -------------------------------
with open("skills.txt", "r") as f:
    skills_list = [skill.strip().lower() for skill in f.readlines()]

# -------------------------------
# Function to extract text from PDF
# -------------------------------
def extract_text_from_pdf(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + " "
    return text.lower()

# -------------------------------
# Function to extract skills from text
# -------------------------------
def extract_skills(text):
    words = tokenize(text)
    filtered_words = [word for word in words if word not in stop_words]

    extracted_skills = set()
    for skill in skills_list:
        # Check if skill appears in text (exact match or as phrase)
        if skill in text:
            extracted_skills.add(skill)

    return extracted_skills

# -------------------------------
# Streamlit UI
# -------------------------------
st.set_page_config(page_title="Smart Resume Analyzer", layout="centered")

st.title("📄 Smart Resume Analyzer & Skill Gap Finder")
st.write("Upload your resume and compare it with a job description")

resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste Job Description Here")

if resume_file and job_description:
    resume_text = extract_text_from_pdf(resume_file)
    jd_text = job_description.lower()

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    matched_skills = resume_skills.intersection(jd_skills)
    missing_skills = jd_skills - resume_skills

    match_percentage = int((len(matched_skills) / len(jd_skills)) * 100) if jd_skills else 0

    st.subheader("📊 Analysis Results")
    st.progress(match_percentage / 100)

    st.write(f"### ✅ Match Percentage: **{match_percentage}%**")

    st.write("### ✔️ Matched Skills")
    st.write(", ".join(sorted(matched_skills)) if matched_skills else "None")

    st.write("### ❌ Missing Skills")
    st.write(", ".join(sorted(missing_skills)) if missing_skills else "None")

    st.success("Analysis Complete 🚀")
