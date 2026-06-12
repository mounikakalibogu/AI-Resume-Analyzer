def match_job_description(
    resume_skills,
    job_description
):

    jd_text = job_description.lower()

    matched = []

    for skill in resume_skills:

        if skill.lower() in jd_text:
            matched.append(skill)

    jd_skills = [
        "Python",
        "Java",
        "SQL",
        "HTML",
        "CSS",
        "JavaScript",
        "Flask",
        "Django",
        "React",
        "Git",
        "Docker",
        "AWS"
    ]

    missing = []

    for skill in jd_skills:

        if skill.lower() in jd_text and skill not in matched:
            missing.append(skill)

    if len(matched) + len(missing) == 0:
        score = 0
    else:
        score = int(
            (len(matched) /
            (len(matched) + len(missing)))
            * 100
        )

    return {
        "score": score,
        "matched": matched,
        "missing": missing
    }