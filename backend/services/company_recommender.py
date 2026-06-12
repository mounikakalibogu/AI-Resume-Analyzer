def recommend_companies(ats_score):

    if ats_score >= 80:
        return [
            "Google",
            "Microsoft",
            "Amazon",
            "Adobe",
            "Salesforce"
        ]

    elif ats_score >= 60:
        return [
            "Infosys",
            "TCS",
            "Wipro",
            "Accenture",
            "Capgemini"
        ]

    else:
        return [
            "Cognizant",
            "HCL",
            "Tech Mahindra",
            "Mphasis",
            "LTIMindtree"
        ]