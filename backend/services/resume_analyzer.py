import re
import pandas as pd


def extract_name(text):

    lines = text.split('\n')

    for line in lines:

        line = line.strip()

        if len(line) > 3 and line.isupper():
            return line

    return "Not Found"


def extract_email(text):

    match = re.search(
        r'[\w\.-]+@[\w\.-]+\.\w+',
        text
    )

    if match:
        return match.group()

    return "Not Found"


def extract_phone(text):

    match = re.search(
        r'(\+91)?[6-9]\d{9}',
        text
    )

    if match:
        return match.group()

    return "Not Found"


def extract_skills(text):

    try:

        df = pd.read_csv(
            "data/skills_dataset.csv"
        )

        skills_list = (
            df["skill"]
            .dropna()
            .tolist()
        )

    except:

        skills_list = [
            "Python",
            "Java",
            "C",
            "C++",
            "SQL",
            "HTML",
            "CSS",
            "JavaScript",
            "Bootstrap",
            "React",
            "Flask",
            "Django",
            "Git",
            "Docker",
            "AWS",
            "Data Structures",
            "Problem Solving"
        ]

    found_skills = []

    text_lower = text.lower()

    for skill in skills_list:

        if skill.lower() in text_lower:
            found_skills.append(skill)

    return list(set(found_skills))


def analyze_resume(text):

    return {

        "name":
            extract_name(text),

        "email":
            extract_email(text),

        "phone":
            extract_phone(text),

        "skills":
            extract_skills(text),

        "projects_count":
            text.lower().count("project"),

        "certifications_count":
            (
                text.lower().count("certificate")
                +
                text.lower().count("certification")
            ),

        "education_found":
            (
                "btech" in text.lower()
                or "b.tech" in text.lower()
                or "engineering" in text.lower()
                or "degree" in text.lower()
            )

    }