def generate_feedback(ats_score, missing_skills):

    feedback = []

    if ats_score >= 80:
        feedback.append("Excellent Resume")

    elif ats_score >= 60:
        feedback.append("Good Resume")

    else:
        feedback.append("Resume Needs Improvement")

    if missing_skills:
        feedback.append(
            "Learn: " +
            ", ".join(missing_skills[:5])
        )

    return " | ".join(feedback)