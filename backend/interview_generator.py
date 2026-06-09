def generate_questions(skills):

    questions = []

    if "PYTHON" in skills:
        questions.extend([
            "Explain List and Tuple.",
            "What is Dictionary in Python?",
            "What is OOP in Python?"
        ])

    if "JAVA" in skills:
        questions.extend([
            "What is Inheritance?",
            "What is Polymorphism?",
            "What is JVM?"
        ])

    if "HTML" in skills:
        questions.extend([
            "What is HTML5?",
            "Difference between Div and Span?"
        ])

    return questions