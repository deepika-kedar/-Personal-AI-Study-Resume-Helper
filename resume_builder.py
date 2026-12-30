from io import BytesIO
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable

def build_resume_pdf(details):
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=A4,
        rightMargin=18*mm, leftMargin=18*mm,
        topMargin=16*mm, bottomMargin=16*mm,
        title=f"{details.get('name', 'Resume')} - Resume",
        author=details.get("name", ""),
    )
    styles = getSampleStyleSheet()
    name_style = ParagraphStyle(
        "CandidateName", parent=styles["Title"], fontName="Helvetica-Bold",
        fontSize=21, leading=25, textColor=colors.HexColor("#172554"),
        alignment=TA_LEFT, spaceAfter=4,
    )
    contact_style = ParagraphStyle(
        "Contact", parent=styles["Normal"], fontSize=9, leading=13,
        textColor=colors.HexColor("#475569"), spaceAfter=8,
    )
    section_style = ParagraphStyle(
        "Section", parent=styles["Heading2"], fontName="Helvetica-Bold",
        fontSize=11, leading=14, textColor=colors.HexColor("#3730A3"),
        spaceBefore=10, spaceAfter=4,
    )
    body_style = ParagraphStyle(
        "BodyCustom", parent=styles["BodyText"], fontSize=9.5, leading=14,
        textColor=colors.HexColor("#1F2937"), spaceAfter=4,
    )
    story = [Paragraph(_safe(details.get("name", "")), name_style)]
    contact = " | ".join(
        _safe(details.get(k, "").strip()) for k in ("email", "phone", "location")
        if details.get(k, "").strip()
    )
    if contact:
        story.append(Paragraph(contact, contact_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#6366F1")))
    sections = [
        ("PROFESSIONAL SUMMARY", "summary"),
        ("TECHNICAL SKILLS", "skills"),
        ("EDUCATION", "education"),
        ("WORK EXPERIENCE", "experience"),
        ("PROJECTS", "projects"),
        ("LANGUAGES", "languages"),
    ]
    for heading, key in sections:
        value = details.get(key, "").strip()
        if value:
            story.append(Paragraph(heading, section_style))
            for line in value.splitlines():
                if line.strip():
                    story.append(Paragraph(_safe(line.strip()), body_style))
    doc.build(story)
    return buffer.getvalue()

def _safe(value):
    from xml.sax.saxutils import escape
    return escape(str(value)).replace("\n", "<br/>")
