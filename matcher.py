
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def read_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text = text + page.extract_text() + "\n"
    return text


resume = read_pdf("resume.pdf")
job = open("job.txt", encoding="utf-8").read()

vectorizer = TfidfVectorizer(stop_words="english")
matrix = vectorizer.fit_transform([resume, job])
score = cosine_similarity(matrix[0], matrix[1])[0][0]
print(f"Match score: {score * 100:.1f}%")

skills_list = [
    "python", "sql", "pandas", "numpy", "scikit-learn", "machine learning",
    "deep learning", "tensorflow", "pytorch", "nlp", "streamlit", "git",
    "github", "docker", "aws", "excel", "java", "javascript", "react",
    "fastapi", "flask", "power bi", "tableau", "linux",
]

resume_lower = resume.lower()
job_lower = job.lower()

matched = []
missing = []

for skill in skills_list:
    if skill in job_lower:
        if skill in resume_lower:
            matched.append(skill)
        else:
            missing.append(skill)

print("Matched skills:", matched)
print("Missing skills:", missing)