from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.units import inch
import io

def generate_pdf(title, summary, action_items, decisions, questions):
    """Generate a PDF report of the meeting analysis."""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    
    # Custom Styles
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=20,
        textColor='#7c3aed'
    )
    
    header_style = ParagraphStyle(
        'HeaderStyle',
        parent=styles['Heading2'],
        fontSize=16,
        spaceBefore=15,
        spaceAfter=10,
        textColor='#06b6d4'
    )
    
    body_style = styles['BodyText']
    body_style.fontSize = 11
    body_style.leading = 14

    elements = []

    # Title
    elements.append(Paragraph(title, title_style))
    elements.append(Spacer(1, 0.2 * inch))

    # Summary
    elements.append(Paragraph("📋 Summary", header_style))
    elements.append(Paragraph(summary, body_style))
    elements.append(Spacer(1, 0.2 * inch))

    # Action Items
    if action_items:
        elements.append(Paragraph("✅ Action Items", header_style))
        elements.append(Paragraph(action_items, body_style))
        elements.append(Spacer(1, 0.2 * inch))

    # Decisions
    if decisions:
        elements.append(Paragraph("🔑 Key Decisions", header_style))
        elements.append(Paragraph(decisions, body_style))
        elements.append(Spacer(1, 0.2 * inch))

    # Questions
    if questions:
        elements.append(Paragraph("❓ Open Questions", header_style))
        elements.append(Paragraph(questions, body_style))
        elements.append(Spacer(1, 0.2 * inch))

    doc.build(elements)
    buffer.seek(0)
    return buffer
