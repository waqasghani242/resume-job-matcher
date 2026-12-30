import re
import streamlit as st
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS_LIST = [
    "python", "sql", "pandas", "numpy", "scikit-learn", "machine learning",
    "deep learning", "tensorflow", "pytorch", "nlp", "streamlit", "git",
    "github", "docker", "aws", "excel", "java", "javascript", "react",
    "fastapi", "flask", "power bi", "tableau", "linux",
]

def has_skill(skill, text):
    pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
    return re.search(pattern, text) is not None

def read_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text = text + page.extract_text() + "\n"
    return text


def get_score(resume, job):
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([resume, job])
    return cosine_similarity(matrix[0], matrix[1])[0][0]


def get_skills(resume, job):
    resume_lower = resume.lower()
    job_lower = job.lower()
    matched = []
    missing = []
    for skill in SKILLS_LIST:
        if has_skill(skill, job_lower):
            if has_skill(skill, resume_lower):
                matched.append(skill)
            else:
                missing.append(skill)
    return matched, missing


st.title("Resume vs Job Description Matcher")

uploaded = st.file_uploader("Apna resume (PDF) upload karein", type="pdf")
job = st.text_area("Job description yahan paste karein", height=250)

if st.button("Match karein"):
    if uploaded is None or job.strip() == "":
        st.warning("Pehle resume upload karein aur job description paste karein.")
    else:
        resume = read_pdf(uploaded)
        score = get_score(resume, job)
        matched, missing = get_skills(resume, job)

        st.metric("Match score", f"{score * 100:.1f}%")
        st.success("Matched skills: " + (", ".join(matched) or "koi nahi"))
        st.error("Missing skills: " + (", ".join(missing) or "koi nahi"))