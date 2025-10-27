# 📄 ATS Resume Expert

**Check how well your resume matches a job description!**

The **ATS Resume Expert** is a web application built with **Streamlit** that simulates the keyword-matching process of an **Applicant Tracking System (ATS)**. It helps job seekers optimize their resumes by comparing the keywords in their PDF resume against a specific job description.

## ✨ Features

* **PDF Resume Processing:** Extracts text content directly from uploaded PDF resumes.
* **Keyword Extraction:** Identifies key nouns and proper nouns from both the resume and the job description using **spaCy**.
* **Match Scoring:** Calculates a precise percentage match score based on the intersection of keywords.
* **Exact Matches:** Lists all keywords that appear in both the resume and the job description.
* **Fuzzy Matches:** Identifies keywords that are semantically or typographically similar (e.g., 'management' and 'manager') using the **`fuzzywuzzy`** library.
* **Missing Keywords:** Highlights critical keywords from the job description that are **not** present in the resume, providing actionable feedback for improvement.

---

## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Prerequisites

You need **Python** installed on your system. This project was developed with Python 3.9+.

### Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/ats-resume-expert.git](https://github.com/YOUR_USERNAME/ats-resume-expert.git)
    cd ats-resume-expert
    ```

2.  **Create and activate a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Linux/macOS
    # .\venv\Scripts\activate  # On Windows
    ```

3.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```
    *Note: You will need to create a `requirements.txt` file based on the packages used in `ats.py`.*

4.  **Download the necessary spaCy model:**
    ```bash
    python -m spacy download en_core_web_sm
    ```

### Running the App

Execute the Streamlit app from your terminal:

```bash
streamlit run ats.py



The application will automatically open in your web browser (usually at http://localhost:8501).

⚙️ Dependencies
The core libraries used in this project are:

Streamlit: For creating the interactive web application interface.

PyPDF2: For reading and extracting text from PDF files.

spaCy: A powerful library for Natural Language Processing (NLP), used for keyword (Noun/Proper Noun) extraction.

fuzzywuzzy: For calculating the similarity ratio between keywords to find "fuzzy" matches.

Suggested requirements.txt content:

streamlit
pypdf2
spacy
fuzzywuzzy
python-Levenshtein
💡 How It Works (Technical Overview)
File Upload and Input: The user uploads a PDF resume and pastes the job description into a text area.

Text Extraction: The extract_text_from_pdf function uses PyPDF2 to read and concatenate text from all pages of the resume.

Keyword Identification: The extract_keywords function uses spaCy's NLP pipeline to:

Tokenize the text.

Determine the Part-of-Speech (POS) for each token.

Filter the tokens to keep only Nouns (NOUN) and Proper Nouns (PROPN), converting them all to lowercase for case-insensitive matching.

Matching and Scoring:

Exact Match: The calculate_match function finds the set intersection of the resume and JD keywords. The score is the count of matched keywords divided by the total number of JD keywords.

Fuzzy Match: The get_similar_keywords function uses fuzzywuzzy.fuzz.ratio() to find pairs of keywords between the two lists that have a similarity ratio greater than 80, indicating a potential near-match.

🤝 Contributing
Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are greatly appreciated.

Fork the Project

Create your Feature Branch (git checkout -b feature/AmazingFeature)

Commit your Changes (git commit -m 'Add some AmazingFeature')

Push to the Branch (git push origin feature/AmazingFeature)

Open a Pull Request

👤 Contact
https://www.linkedin.com/in/stellardaksh

Project Link: https://github.com/StellarDaksh/ats_resume_expert
