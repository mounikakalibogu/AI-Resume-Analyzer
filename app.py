from flask import Flask, render_template, request, send_file
import os
import sqlite3

from backend.services.save_report import save_report
from backend.services.resume_suggestions import generate_suggestions
from backend.services.cover_letter_generator import generate_cover_letter
from backend.services.resume_parser import parse_resume
from backend.services.resume_analyzer import analyze_resume
from backend.services.ats_calculator import calculate_ats
from backend.services.missing_skills import find_missing_skills
from backend.services.feedback_generator import generate_feedback
from backend.services.role_recommender import recommend_roles
from backend.services.interview_generator import generate_questions
from backend.services.company_recommender import recommend_companies
from backend.services.readiness_predictor import predict_readiness
from backend.services.pdf_generator import generate_pdf_report

app = Flask(__name__)

UPLOAD_FOLDER = "resumes"
REPORT_FOLDER = "reports"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/upload')
def upload_page():
    return render_template("upload.html")


@app.route('/upload', methods=['POST'])
def upload_resume():

    if 'resume' not in request.files:
        return "No file selected"

    file = request.files['resume']

    if file.filename == '':
        return "Please select a resume"

    filepath = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    file.save(filepath)

    # Parse Resume
    resume_text = parse_resume(filepath)

    # Analyze Resume
    analysis = analyze_resume(resume_text)

    # ATS Score
    ats_score = calculate_ats(
        analysis['skills'],
        analysis['projects_count'],
        analysis['certifications_count'],
        analysis['education_found']
    )

    # Missing Skills
    missing_skills = find_missing_skills(
        analysis['skills']
    )

    # Feedback
    feedback = generate_feedback(
        ats_score,
        missing_skills
    )

    # Suggestions
    suggestions = generate_suggestions(
        missing_skills,
        ats_score
    )

    # Recommended Roles
    roles = recommend_roles(
        analysis['skills']
    )

    # Cover Letter
    if roles:
        cover_letter = generate_cover_letter(
            analysis['name'],
            analysis['skills'],
            roles[0]
        )
    else:
        cover_letter = "No suitable role found."

    # Interview Questions
    questions = generate_questions(
        analysis['skills']
    )

    # Companies
    companies = recommend_companies(
        ats_score
    )

    # Readiness
    readiness = predict_readiness(
        ats_score
    )

    # Save History
    save_report(
        analysis['name'],
        analysis['email'],
        ats_score,
        readiness
    )

    # Generate PDF Report
    generate_pdf_report(
        "reports/resume_report.pdf",
        analysis,
        ats_score,
        missing_skills,
        roles,
        companies,
        readiness
    )

    return render_template(
        "dashboard.html",
        name=analysis['name'],
        email=analysis['email'],
        phone=analysis['phone'],
        ats_score=ats_score,
        skills=analysis['skills'],
        skill_count=len(analysis['skills']),
        missing_skills=missing_skills,
        feedback=feedback,
        suggestions=suggestions,
        roles=roles,
        companies=companies,
        questions=questions,
        readiness=readiness,
        cover_letter=cover_letter
    )


@app.route('/download-report')
def download_report():

    return send_file(
        "reports/resume_report.pdf",
        as_attachment=True
    )


@app.route('/history')
def history():

    conn = sqlite3.connect(
        "resume_analyzer.db"
    )

    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, name, email, ats_score, readiness
    FROM reports
    ORDER BY id DESC
    """)

    reports = cursor.fetchall()

    conn.close()

    return render_template(
        "history.html",
        reports=reports
    )


if __name__ == "__main__":
    app.run(
        debug=True
    )