
from pypdf import PdfReader

reader = PdfReader("resume.pdf")

text = ""
for page in reader.pages:
    text = text + page.extract_text()

print("Pages:", len(reader.pages))
print("Characters:", len(text))
print(text[:200])