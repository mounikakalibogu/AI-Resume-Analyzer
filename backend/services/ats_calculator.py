def calculate_ats(
    skills,
    projects,
    certifications,
    education
):

    score = 0

    # Skills (40)

    score += min(
        len(skills) * 2,
        40
    )

    # Projects (20)

    score += min(
        projects * 10,
        20
    )

    # Certifications (15)

    score += min(
        certifications * 5,
        15
    )

    # Education (15)

    if education:
        score += 15

    # Formatting (10)

    score += 10

    return min(score, 100)