import pdfplumber
import re
import spacy

nlp = spacy.load("en_core_web_sm")

# Extract text
def extract_text(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

# Clean text
def clean_text(text):
    return re.sub(r'\s+', ' ', text).lower()

# Extract email
def extract_email(text):
    match = re.findall(r'\S+@\S+', text)
    return match[0] if match else ""

# Extract skills
def extract_skills(text):
    skills_db = [
        "python", "sql", "pandas", "numpy",
        "data analysis", "machine learning",
        "matplotlib", "seaborn", "beautifulsoup",
        "data cleaning", "requests"
    ]
    return [skill for skill in skills_db if skill in text]

# 🔥 NEW: Section extractor
def get_section(text, start_keywords, end_keywords):
    lines = text.split("\n")
    section = []
    capture = False

    for line in lines:
        line_lower = line.lower()

        # Start section
        if any(k in line_lower for k in start_keywords):
            capture = True
            continue

        # Stop section
        if capture and any(k in line_lower for k in end_keywords):
            break

        if capture:
            section.append(line.strip())

    return section

# ✅ EDUCATION
def extract_education(text):
    pattern = r"education(.*?)(technical skills|projects|certificates|skills)"
    match = re.search(pattern, text, re.DOTALL)

    if match:
        return [match.group(1).strip()]
    return []
# ✅ PROJECTS
def extract_projects(text):
    projects = []

    # Extract only PROJECTS section
    pattern = r"projects(.*?)(relevant coursework|certificates|skills)"
    match = re.search(pattern, text, re.DOTALL)

    if match:
        content = match.group(1)

        # Split by numbers like 1., 2., 3.
        items = re.split(r"\d+\.", content)

        for item in items:
            item = item.strip()

            # Take only first line (title)
            if item:
                title = item.split("\n")[0].strip()

                # Clean bullets/symbols
                title = re.sub(r"[•\-]", "", title)

                # Avoid long sentences
                if len(title.split()) < 10:
                    projects.append(title)

    return projects[:3]
# ✅ CERTIFICATES
def extract_certificates(text):
    pattern = r"certificates(.*?)(skills|$)"
    match = re.search(pattern, text, re.DOTALL)

    if match:
        content = match.group(1)
        return [line.strip() for line in content.split("\n") if line.strip()]

    return []