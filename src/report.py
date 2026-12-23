"""Create the PDF risk report."""
from datetime import date
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table

CONSULT_MESSAGE = "Please consult a doctor for proper testing and advice."
DISCLAIMER = ("This is a student project for preliminary risk screening, "
              "not a medical diagnosis.")


def generate_pdf(patient, inputs, result, insights, path):
    """Write the report to path and return the path."""
    styles = getSampleStyleSheet()

    def text(words, style="Normal"):
        # escape() stops characters such as & or < from breaking the PDF
        return Paragraph(escape(str(words)), styles[style])

    rows = [["Health value", "Reading"]]
    rows += [[name, str(value)] for name, value in inputs.items()]
    table = Table(rows, colWidths=[220, 100])
    table.setStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
    ])

    story = [
        text("Diabetes Risk Screening Report", "Title"),
        text(f"Date: {date.today():%d-%m-%Y}"),
        text(f"Patient name: {patient['name']}"),
        text(f"Patient ID: {patient['patient_id']}"),
        Spacer(1, 12),
        table,
        Spacer(1, 12),
        text(f"Risk level: {result['risk_level']} "
             f"({result['risk_percent']:.1f}%)", "Heading2"),
        text("Health insights", "Heading2"),
    ]
    story += [text(f"- {item}") for item in insights]
    story += [Spacer(1, 12), text(CONSULT_MESSAGE), text(DISCLAIMER, "Italic")]

    SimpleDocTemplate(str(path)).build(story)
    return path
