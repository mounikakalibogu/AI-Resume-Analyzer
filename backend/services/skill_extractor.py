import pandas as pd

def extract_skills(text):

    skills = []

    df = pd.read_csv(
        "data/skills_dataset.csv",
        header=None
    )

    skill_list = df[0].tolist()

    text = text.lower()

    for skill in skill_list:

        if skill.lower() in text:

            skills.append(skill)

    return skills