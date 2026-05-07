from flask import Flask, request, jsonify
from flask_cors import CORS

from parser import (
    extract_text,
    clean_text,
    extract_email,
    extract_skills,
    extract_education,
    extract_projects,
    extract_certificates
)

app = Flask(__name__)
CORS(app)

# Home route
@app.route('/')
def home():
    return "Resume Parser API Running"

# ✅ FIXED SMART SCORING
def calculate_score(resume_text, job_desc):
    job_keywords = list(set(job_desc.lower().split()))

    matched = sum(1 for word in job_keywords if word in resume_text)

    base_score = (matched / len(job_keywords)) * 100

    # Reduce over-scoring
    penalty = 15 if base_score > 80 else 0

    # Bonus for strong skills
    bonus_keywords = ["python", "sql", "pandas"]
    bonus = sum(1 for k in bonus_keywords if k in resume_text) * 3

    final_score = base_score + bonus - penalty

    return round(max(min(final_score, 100), 0), 2)

# API
@app.route('/analyze', methods=['POST'])
def analyze():
    if 'resume' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['resume']
    job_desc = request.form.get('job_desc', "")

    text = extract_text(file)
    clean = clean_text(text)

    email = extract_email(clean)
    skills = extract_skills(clean)
    education = extract_education(clean)
    projects = extract_projects(clean)
    certificates = extract_certificates(clean)

    score = calculate_score(clean, job_desc)

    return jsonify({
        "email": email,
        "skills": skills,
        "education": education,
        "projects": projects,
        "certificates": certificates,
        "score": score
    })

# Run server
if __name__ == "__main__":
    app.run(debug=True)