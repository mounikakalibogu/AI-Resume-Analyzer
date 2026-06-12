def generate_cover_letter(
    name,
    skills,
    role
):

    return f"""
Dear Hiring Manager,

I am excited to apply for the {role} position.

My skills include:

{', '.join(skills)}

I am eager to contribute to your organization
and continuously improve my technical skills.

Sincerely,

{name}
"""