def get_company_matches(skills):

    companies = []

    if "PYTHON" in skills:
        companies.append(("Infosys",95))
        companies.append(("TCS",90))
        companies.append(("Wipro",88))

    if "HTML" in skills:
        companies.append(("Zoho",85))
        companies.append(("Cognizant",80))

    if "JAVA" in skills:
        companies.append(("Accenture",92))
        companies.append(("HCL",89))

    return companies