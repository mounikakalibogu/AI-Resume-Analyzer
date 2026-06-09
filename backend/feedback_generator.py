def generate_feedback(score, skills):

    feedback = []

    if score >= 80:
        feedback.append("Excellent Resume")
    elif score >= 60:
        feedback.append("Good Resume")
    else:
        feedback.append("Needs Improvement")

    if len(skills) < 5:
        feedback.append("Add more technical skills")

    feedback.append("Add LinkedIn Profile")
    feedback.append("Add GitHub Profile")
    feedback.append("Add More Projects")
    feedback.append("Add Internship Experience")

    return feedback