def recommend_roles(skills):

    roles = []

    if "Python" in skills:
        roles.append("Python Developer")

    if "SQL" in skills:
        roles.append("Backend Developer")

    if "HTML" in skills and "CSS" in skills and "JavaScript" in skills:
        roles.append("Frontend Developer")

    if "Python" in skills and "SQL" in skills:
        roles.append("Software Engineer")

    if ("HTML" in skills and "CSS" in skills and
        "JavaScript" in skills and "Python" in skills):
        roles.append("Full Stack Developer")

    return list(set(roles))