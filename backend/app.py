from flask import Flask, render_template, request
import os
import fitz

app = Flask(
    __name__,
    template_folder="../frontend/templates"
)

UPLOAD_FOLDER = "../uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


def extract_text_from_pdf(pdf_path):
    text = ""

    pdf = fitz.open(pdf_path)

    for page in pdf:
        text += page.get_text()

    pdf.close()

    return text


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    if "resume" not in request.files:
        return "No file uploaded"

    file = request.files["resume"]

    if file.filename == "":
        return "No file selected"

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    filepath = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    file.save(filepath)

    text = extract_text_from_pdf(filepath)

    upper_text = text.upper()

    skills = []

    skill_keywords = [
        "PYTHON",
        "JAVA",
        "HTML",
        "CSS",
        "JAVASCRIPT",
        "SQL",
        "C",
        "C++",
        "BOOTSTRAP"
    ]

    for skill in skill_keywords:
        if skill in upper_text:
            skills.append(skill)

    important_skills = [
        "GIT",
        "DJANGO",
        "FLASK",
        "REACT"
    ]

    missing_skills = []

    for skill in important_skills:
        if skill not in upper_text:
            missing_skills.append(skill)

    score = 50

    score += len(skills) * 5

    if "PROJECT" in upper_text:
        score += 10

    if "CERTIFICATION" in upper_text:
        score += 10

    if "INTERNSHIP" in upper_text:
        score += 10

    if score > 100:
        score = 100

    ats_score = score - (len(missing_skills) * 2)

    if ats_score < 0:
        ats_score = 0

    if score >= 90:
        category = "Excellent Resume"
        rank = "A+"
    elif score >= 80:
        category = "Good Resume"
        rank = "A"
    elif score >= 70:
        category = "Average Resume"
        rank = "B"
    else:
        category = "Needs Improvement"
        rank = "C"

    suggestions = []

    if "GIT" not in upper_text:
        suggestions.append("Learn Git and GitHub")

    if "DJANGO" not in upper_text:
        suggestions.append("Learn Django")

    if "FLASK" not in upper_text:
        suggestions.append("Build Flask Projects")

    if "REACT" not in upper_text:
        suggestions.append("Learn React")

    if score >= 90:
        feedback = "Excellent Resume. Your profile is strong and industry ready."
    elif score >= 75:
        feedback = "Good Resume. Add GitHub projects and modern frameworks."
    else:
        feedback = "Resume needs improvement."

    companies = [
        "Google",
        "Amazon",
        "Microsoft",
        "Oracle",
        "IBM",
        "Infosys",
        "Zoho",
        "Freshworks",
        "Accenture"
    ]

    jobs = [
        "Python Developer",
        "Java Developer",
        "Web Developer",
        "Software Engineer"
    ]

    questions = [
        "What is Python?",
        "Difference between List and Tuple?",
        "What is OOP in Python?",
        "What is JVM?",
        "What is Inheritance?",
        "What is Polymorphism?",
        "What is JOIN?",
        "Difference between WHERE and HAVING?",
        "What is HTML5?"
    ]

    return render_template(
        "result.html",
        score=score,
        ats_score=ats_score,
        rank=rank,
        category=category,
        skills=skills,
        missing_skills=missing_skills,
        suggestions=suggestions,
        feedback=feedback,
        companies=companies,
        jobs=jobs,
        questions=questions,
        text=text
    )


if __name__ == "__main__":
    app.run(
        debug=True,
        host="127.0.0.1",
        port=8000
    )