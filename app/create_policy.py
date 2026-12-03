from pathlib import Path
from PIL import Image, ImageDraw
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image as PDFImage,
    PageBreak,
)

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent

POLICY_DIR = BASE_DIR / "data" / "policy"
IMAGE_DIR = BASE_DIR / "data" / "images"

POLICY_DIR.mkdir(parents=True, exist_ok=True)
IMAGE_DIR.mkdir(parents=True, exist_ok=True)

PDF_PATH = POLICY_DIR / "employee_policy.pdf"


# --------------------------------------------------
# 1. CREATE A FLOWCHART IMAGE
# --------------------------------------------------

def create_flowchart():

    img = Image.new("RGB", (1000, 600), "white")
    draw = ImageDraw.Draw(img)

    boxes = [
        (350, 30, 650, 110, "Employee submits leave request"),
        (350, 170, 650, 250, "Manager reviews request"),
        (350, 310, 650, 390, "Approval or rejection"),
        (350, 450, 650, 530, "Employee receives notification"),
    ]

    for x1, y1, x2, y2, text in boxes:
        draw.rounded_rectangle(
            (x1, y1, x2, y2),
            radius=15,
            fill="#DCEEFF",
            outline="#245A85",
            width=4
        )

        draw.text(
            (x1 + 35, y1 + 30),
            text,
            fill="black"
        )

    # Draw arrows
    for y in [110, 250, 390]:
        draw.line((500, y, 500, y + 60), fill="black", width=5)
        draw.polygon(
            [(490, y + 50), (510, y + 50), (500, y + 65)],
            fill="black"
        )

    image_path = IMAGE_DIR / "leave_approval_flowchart.png"
    img.save(image_path)

    return image_path


# --------------------------------------------------
# 2. CREATE AN ILLUSTRATIVE OFFICE IMAGE
# --------------------------------------------------

def create_office_image():

    img = Image.new("RGB", (800, 450), "#EAF3F8")
    draw = ImageDraw.Draw(img)

    # Office building
    draw.rectangle(
        (250, 100, 550, 380),
        fill="#B8D8EA",
        outline="#245A85",
        width=5
    )

    # Windows
    for x in [290, 390, 490]:
        for y in [140, 220]:
            draw.rectangle(
                (x, y, x + 55, y + 55),
                fill="#FFFFFF",
                outline="#245A85",
                width=3
            )

    # Door
    draw.rectangle(
        (365, 290, 435, 380),
        fill="#245A85"
    )

    draw.text(
        (290, 35),
        "ABC TECHNOLOGIES - OFFICE",
        fill="#173B57"
    )

    image_path = IMAGE_DIR / "office_illustration.png"
    img.save(image_path)

    return image_path


# --------------------------------------------------
# 3. GENERATE POLICY PDF
# --------------------------------------------------

def create_policy_pdf():

    flowchart_path = create_flowchart()
    office_path = create_office_image()

    doc = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    styles.add(
        ParagraphStyle(
            name="SectionHeading",
            parent=styles["Heading2"],
            textColor=colors.HexColor("#245A85"),
            spaceBefore=15,
            spaceAfter=8
        )
    )

    story = []

    # Cover page
    story.append(
        Paragraph(
            "ABC TECHNOLOGIES",
            styles["Title"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Employee Leave & Attendance Policy",
            styles["Heading1"]
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            "Document Version: 1.0<br/>"
            "Effective Date: 01 January 2026<br/>"
            "Document Type: Internal HR Policy<br/>"
            "Status: Sample Policy for RAG Assignment",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 25))

    story.append(
        PDFImage(str(office_path), width=400, height=225)
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "This is a fictional company policy created "
            "for educational and AI-based document processing purposes.",
            styles["Italic"]
        )
    )

    story.append(PageBreak())

    # Section 1
    story.append(
        Paragraph("1. Purpose and Scope", styles["SectionHeading"])
    )

    story.append(
        Paragraph(
            "This policy defines leave entitlements, attendance "
            "requirements, leave approval procedures and work-from-home "
            "guidelines for employees of ABC Technologies. "
            "It applies to all full-time employees.",
            styles["BodyText"]
        )
    )

    # Section 2
    story.append(
        Paragraph("2. Annual Leave Entitlement", styles["SectionHeading"])
    )

    leave_data = [
        ["Leave Type", "Annual Entitlement", "Approval Required"],
        ["Casual Leave", "12 days", "Manager"],
        ["Sick Leave", "10 days", "Manager"],
        ["Earned Leave", "15 days", "Manager"],
        ["Emergency Leave", "As applicable", "Manager + HR"],
    ]

    table = Table(
        leave_data,
        colWidths=[150, 140, 150]
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#245A85")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 1, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8),
            ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke),
        ])
    )

    story.append(table)

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            "Employees must submit leave requests through the "
            "official HR portal. Leave entitlement is calculated "
            "on a yearly basis.",
            styles["BodyText"]
        )
    )

    # Section 3
    story.append(
        Paragraph("3. Attendance Policy", styles["SectionHeading"])
    )

    story.append(
        Paragraph(
            "Standard working hours are 9:00 AM to 6:00 PM, "
            "Monday to Friday. Employees are expected to record "
            "their attendance through the company's attendance system.",
            styles["BodyText"]
        )
    )

    story.append(
        Paragraph(
            "Employees should inform their reporting manager if "
            "they expect to arrive late or need to leave early.",
            styles["BodyText"]
        )
    )

    # Section 4
    story.append(
        Paragraph("4. Work From Home Policy", styles["SectionHeading"])
    )

    story.append(
        Paragraph(
            "Employees may request up to 2 work-from-home days "
            "per week, subject to manager approval and business "
            "requirements. Requests must be submitted at least "
            "one working day in advance.",
            styles["BodyText"]
        )
    )

    # Section 5
    story.append(
        Paragraph("5. Leave Approval Process", styles["SectionHeading"])
    )

    story.append(
        Paragraph(
            "The following diagram illustrates the standard "
            "leave approval process.",
            styles["BodyText"]
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        PDFImage(str(flowchart_path), width=450, height=270)
    )

    # Section 6
    story.append(
        Paragraph("6. Leave Application Rules", styles["SectionHeading"])
    )

    story.append(
        Paragraph(
            "1. Planned leave should be requested at least "
            "3 working days in advance.<br/>"
            "2. Emergency leave should be communicated to the "
            "manager as soon as possible.<br/>"
            "3. Leave is subject to approval.<br/>"
            "4. Employees must check their available leave balance "
            "before submitting a request.",
            styles["BodyText"]
        )
    )

    # Section 7
    story.append(
        Paragraph("7. HR Escalation", styles["SectionHeading"])
    )

    story.append(
        Paragraph(
            "For leave balance discrepancies or policy-related "
            "questions, employees should contact the HR department "
            "through the official HR helpdesk.",
            styles["BodyText"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "End of Document",
            styles["Italic"]
        )
    )

    doc.build(story)

    print("Policy PDF created successfully!")
    print(f"PDF Location: {PDF_PATH}")
    print(f"Images Location: {IMAGE_DIR}")


if __name__ == "__main__":
    create_policy_pdf()