def analyze_resume(text):

    skills_database = [
        "python",
        "java",
        "c",
        "c++",
        "html",
        "css",
        "javascript",
        "sql",
        "flask",
        "bootstrap",
        "react"
    ]

    found_skills = []

    text = text.lower()

    for skill in skills_database:

        if skill in text:
            found_skills.append(skill)

    score = len(found_skills) * 10

    if score > 100:
        score = 100

    return found_skills, score