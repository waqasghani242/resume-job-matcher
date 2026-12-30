
# Resume vs Job Description Matcher

![App screenshot](demo.png)

A small Streamlit app that compares a resume (PDF) with a job description and shows:

- an overall **match score**
- **matched skills** (in both the resume and the job)
- **missing skills** (in the job but not in the resume)

## How it works

1. The resume text is extracted from the PDF with `pypdf`.
2. Both texts are converted to numbers with **TF-IDF** (scikit-learn).
3. **Cosine similarity** measures how close the two texts are (0% to 100%).
4. A list of common skills is checked against both texts to find matched and missing skills.

## Run it locally

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m streamlit run app.py
```

Then upload a resume PDF, paste a job description, and click **Match karein**.

## Limitations

- The score compares the whole text, so a long job ad against a short resume gives a low score. The skills lists are usually more useful than the percentage.
- Skills are found by simple text search from a fixed list, so short names can match inside other words.
- Scanned PDFs (images) do not work, because the text cannot be extracted.

## Ideas for the future

- Better skill matching and a larger skills list
- Sentence embeddings instead of TF-IDF
- Support for DOCX resumes