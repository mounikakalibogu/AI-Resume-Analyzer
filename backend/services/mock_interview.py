def get_mock_questions(role):

    if role == "Python Developer":
        return [
            "What is Python?",
            "What are decorators?",
            "Explain OOP concepts.",
            "What is Flask?",
            "Difference between list and tuple?"
        ]

    elif role == "Backend Developer":
        return [
            "What is SQL?",
            "What is a Primary Key?",
            "Explain JOINs.",
            "What is normalization?"
        ]

    return [
        "Tell me about yourself."
    ]