from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf_report(
    filename,
    analysis,
    ats_score,
    missing_skills,
    roles,
    companies,
    readiness
):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "AI Resume Analysis Report",
            styles['Title']
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            f"Name: {analysis['name']}",
            styles['Normal']
        )
    )

    elements.append(
        Paragraph(
            f"Email: {analysis['email']}",
            styles['Normal']
        )
    )

    elements.append(
        Paragraph(
            f"Phone: {analysis['phone']}",
            styles['Normal']
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            f"ATS Score: {ats_score}%",
            styles['Heading2']
        )
    )

    elements.append(
        Paragraph(
            f"Skills Found: {', '.join(analysis['skills'])}",
            styles['Normal']
        )
    )

    elements.append(
        Paragraph(
            f"Missing Skills: {', '.join(missing_skills)}",
            styles['Normal']
        )
    )

    elements.append(
        Paragraph(
            f"Recommended Roles: {', '.join(roles)}",
            styles['Normal']
        )
    )

    elements.append(
        Paragraph(
            f"Recommended Companies: {', '.join(companies)}",
            styles['Normal']
        )
    )

    elements.append(
        Paragraph(
            f"Interview Readiness: {readiness}",
            styles['Normal']
        )
    )

    doc.build(elements)