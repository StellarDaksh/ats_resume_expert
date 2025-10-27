import streamlit as st
from PyPDF2 import PdfReader
from fuzzywuzzy import fuzz
import spacy




nlp = spacy.load("en_core_web_sm")


def extract_text_from_pdf(pdf_file):
    pdf_reader = PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

def extract_keywords(text):
    
    doc = nlp(text.lower())
    keywords = [token.text for token in doc if token.is_alpha and token.pos_ in ['NOUN', 'PROPN']]
    return set(keywords)

def calculate_match(resume_keywords, jd_keywords):
    matched_keywords = resume_keywords.intersection(jd_keywords)
    match_score = len(matched_keywords) / len(jd_keywords) * 100 if jd_keywords else 0
    return round(match_score, 2), matched_keywords

def get_similar_keywords(resume_keywords, jd_keywords):
    similar = []
    for jd_kw in jd_keywords:
        for resume_kw in resume_keywords:
            ratio = fuzz.ratio(jd_kw, resume_kw)
            if ratio > 80 and jd_kw != resume_kw:
                similar.append((jd_kw, resume_kw, ratio))
    return similar


st.set_page_config(page_title="ATS Resume Expert", layout="centered")
st.title("📄 ATS Resume Expert")
st.write("Check how well your resume matches a job description!")


resume_file = st.file_uploader("Upload Your Resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste the Job Description Here")
analyze_clicked = st.button("Analyze")

if analyze_clicked:
    if resume_file and job_description:
        with st.spinner("Analyzing..."):
            
            resume_text = extract_text_from_pdf(resume_file)

            resume_keywords = extract_keywords(resume_text)
            jd_keywords = extract_keywords(job_description)

            score, matched = calculate_match(resume_keywords, jd_keywords)
            similar = get_similar_keywords(resume_keywords, jd_keywords)

            st.success(f"✅ Match Score: {score}%")
            st.markdown("### ✅ Matched Keywords:")
            st.write(sorted(list(matched)) if matched else "No exact matches found.")

            st.markdown("### 🔍 Similar Keywords (Fuzzy Matches):")
            if similar:
                for jd_kw, res_kw, ratio in similar:
                    st.write(f"**{jd_kw}** ↔ _{res_kw}_ ({ratio}% match)")
            else:
                st.write("No similar keywords found.")

            missing = jd_keywords - resume_keywords
            if missing:
                st.markdown("### ❌ Missing Keywords (Consider Adding):")
                st.write(sorted(list(missing)))
            else:
                st.success("Your resume covers all major keywords!")
    else:
        st.warning("⚠️ Please upload a resume and paste a job description.")
