def generate_questions(skills):

    questions = []

    if "Python" in skills:
        questions.extend([
            "What is Python?",
            "Explain OOP concepts.",
            "What is Flask?"
        ])

    if "SQL" in skills:
        questions.extend([
            "What is a Primary Key?",
            "Difference between DELETE and TRUNCATE?"
        ])

    return questions