def generate_suggestions(missing_skills, ats_score):

    suggestions = []

    if ats_score < 80:
        suggestions.append(
            "Add more projects to improve ATS score."
        )

    if missing_skills:
        suggestions.append(
            "Learn: " +
            ", ".join(missing_skills[:5])
        )

    suggestions.append(
        "Add GitHub profile."
    )

    suggestions.append(
        "Add LinkedIn profile."
    )

    suggestions.append(
        "Add internships and certifications."
    )

    return suggestions