import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from datetime import datetime

def generate_health_report(filepath, username, email, bmi_data, prediction_data):
    """
    Generate a professional PDF health report for the user.
    
    Parameters:
    - filepath: path where the PDF will be saved.
    - username: user's name
    - email: user's email
    - bmi_data: dict with keys 'height' (m), 'weight' (kg), 'bmi' (float), 'category' (str)
    - prediction_data: dict with keys 'symptoms' (list of str), 'predicted_disease' (str), 
                        'confidence_score' (float), 'risk_level' (str), 'precautions' (list of str),
                        'diet_recommend' (str), 'diet_avoid' (str)
    """
    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    # Page setup
    doc = SimpleDocTemplate(
        filepath,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )
    
    story = []
    
    # Styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    # Primary: Dark Navy Blue (#1E3A8A), Secondary: Teal (#10B981)
    primary_color = colors.HexColor("#1E3A8A")
    secondary_color = colors.HexColor("#10B981")
    text_color = colors.HexColor("#374151")
    
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=primary_color,
        spaceAfter=15
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor("#6B7280"),
        spaceAfter=20
    )
    
    h1_style = ParagraphStyle(
        'H1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=16,
        leading=20,
        textColor=primary_color,
        spaceBefore=15,
        spaceAfter=10,
        keepWithNext=True
    )
    
    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=text_color,
        spaceAfter=8
    )
    
    bullet_style = ParagraphStyle(
        'Bullet',
        parent=body_style,
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=4
    )
    
    disclaimer_style = ParagraphStyle(
        'Disclaimer',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#9CA3AF"),
        spaceBefore=20
    )
    
    # Header Section
    story.append(Paragraph("AI SMART HEALTHCARE ASSISTANT", title_style))
    story.append(Paragraph(f"Personal Health & Diagnostic Report — Generated on {datetime.now().strftime('%Y-%m-%d %H:%M')}", subtitle_style))
    story.append(Spacer(1, 10))
    
    # 1. User & BMI Information Section
    story.append(Paragraph("1. Patient Profile & BMI Analysis", h1_style))
    
    bmi_val = bmi_data.get('bmi', 0.0)
    category = bmi_data.get('category', 'Unknown')
    height = bmi_data.get('height', 0.0)
    weight = bmi_data.get('weight', 0.0)
    
    profile_data = [
        [Paragraph("<b>Patient Name:</b>", body_style), Paragraph(username, body_style),
         Paragraph("<b>Date of Report:</b>", body_style), Paragraph(datetime.now().strftime('%Y-%m-%d'), body_style)],
        [Paragraph("<b>Email:</b>", body_style), Paragraph(email, body_style),
         Paragraph("<b>Height:</b>", body_style), Paragraph(f"{height:.2f} m", body_style)],
        [Paragraph("<b>Weight:</b>", body_style), Paragraph(f"{weight:.2f} kg", body_style),
         Paragraph("<b>Calculated BMI:</b>", body_style), Paragraph(f"{bmi_val:.1f} ({category})", body_style)]
    ]
    
    profile_table = Table(profile_data, colWidths=[100, 150, 100, 150])
    profile_table.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor("#E5E7EB")),
    ]))
    
    story.append(profile_table)
    story.append(Spacer(1, 15))
    
    # 2. Disease Prediction Results
    story.append(Paragraph("2. Symptom Checker & Clinical Assessment", h1_style))
    
    symptoms_checked = ", ".join([s.replace("_", " ").title() for s in prediction_data.get('symptoms', [])])
    predicted_disease = prediction_data.get('predicted_disease', 'N/A')
    confidence = prediction_data.get('confidence_score', 0.0) * 100
    risk_level = prediction_data.get('risk_level', 'Unknown')
    
    # Risk color mapping
    risk_colors = {
        "Low": colors.HexColor("#10B981"),       # Green
        "Moderate": colors.HexColor("#F59E0B"),  # Amber
        "High": colors.HexColor("#EF4444")        # Red
    }
    risk_color = risk_colors.get(risk_level, primary_color)
    
    assessment_data = [
        [Paragraph("<b>Symptoms Checked:</b>", body_style), Paragraph(symptoms_checked, body_style)],
        [Paragraph("<b>Predicted Potential Condition:</b>", body_style), Paragraph(f"<b>{predicted_disease}</b>", body_style)],
        [Paragraph("<b>Diagnostic Confidence:</b>", body_style), Paragraph(f"{confidence:.1f}%", body_style)],
        [Paragraph("<b>Assessment Risk Level:</b>", body_style), Paragraph(f"<font color='{risk_color.hexval()}'><b>{risk_level}</b></font>", body_style)]
    ]
    
    assessment_table = Table(assessment_data, colWidths=[150, 350])
    assessment_table.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor("#E5E7EB")),
    ]))
    story.append(assessment_table)
    story.append(Spacer(1, 15))
    
    # 3. Precautions and Recommendations
    story.append(Paragraph("3. Recommended Precautions & Action Plan", h1_style))
    story.append(Paragraph("To manage your symptoms and potential condition, it is highly recommended to follow these precautions:", body_style))
    
    precautions = prediction_data.get('precautions', [])
    if precautions:
        for prec in precautions:
            story.append(Paragraph(f"• {prec}", bullet_style))
    else:
        story.append(Paragraph("• Rest and monitor symptoms closely.", bullet_style))
        story.append(Paragraph("• Stay hydrated and eat clean, home-cooked food.", bullet_style))
    story.append(Spacer(1, 10))
    
    # 4. Dietary Advice
    story.append(Paragraph("4. Dietary Recommendations", h1_style))
    diet_rec = prediction_data.get('diet_recommend', 'N/A')
    diet_avoid = prediction_data.get('diet_avoid', 'N/A')
    
    diet_data = [
        [Paragraph("<b>Recommended Foods:</b>", body_style), Paragraph(diet_rec, body_style)],
        [Paragraph("<b>Foods to Avoid:</b>", body_style), Paragraph(diet_avoid, body_style)]
    ]
    diet_table = Table(diet_data, colWidths=[130, 370])
    diet_table.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F9FAFB")),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor("#E5E7EB")),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('LINEBELOW', (0,0), (1,0), 0.5, colors.HexColor("#E5E7EB")),
    ]))
    story.append(diet_table)
    story.append(Spacer(1, 20))
    
    # Divider line
    divider = Table([[""]], colWidths=[500])
    divider.setStyle(TableStyle([
        ('LINEBELOW', (0,0), (-1,-1), 1, colors.HexColor("#D1D5DB")),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(divider)
    story.append(Spacer(1, 10))
    
    # Disclaimer
    story.append(Paragraph(
        "<b>⚠️ Medical Disclaimer:</b> This health report is generated by the AI Smart Healthcare Assistant "
        "using clinical data models. It is designed to provide quick informational assessments and does not constitute "
        "professional medical diagnosis, advice, or treatment. Always consult a qualified physician or healthcare "
        "provider for any medical concerns or emergency treatments. The developers of this application are not "
        "responsible for any decisions made based on this automated report.",
        disclaimer_style
    ))
    
    # Build Document
    doc.build(story)
    print(f"PDF Health Report saved to {filepath}")
    return filepath
