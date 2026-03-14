from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

def generate_invoice(bill_id, patient_name, consultation, medicine, lab, room, total):
    filename = f"Invoice_{bill_id}_{patient_name.replace(' ', '_')}.pdf"
    p = canvas.Canvas(filename, pagesize=letter)
    width, height = letter

    # Header
    p.setFont("Helvetica-Bold", 24)
    p.drawCentredString(width/2, height - 50, "SmartCare Hospital")
    p.setFont("Helvetica", 12)
    p.drawCentredString(width/2, height - 70, "123 Medical Plaza, Health City")
    p.drawCentredString(width/2, height - 85, "Contact: +1 800-SMART-CARE")

    p.line(50, height - 100, width - 50, height - 100)

    # Patient Info
    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, height - 130, f"Invoice ID: #INV-{bill_id}")
    p.drawString(50, height - 150, f"Patient: {patient_name}")
    p.drawString(width - 200, height - 130, f"Date: {os.popen('date /t').read().strip()}")

    # Table Header
    p.setFont("Helvetica-Bold", 12)
    p.drawString(50, height - 200, "Description")
    p.drawRightString(width - 50, height - 200, "Amount ($)")
    p.line(50, height - 205, width - 50, height - 205)

    # Table Content
    y = height - 230
    p.setFont("Helvetica", 12)
    items = [
        ("Consultation Fee", f"{consultation:.2f}"),
        ("Medicine Charges", f"{medicine:.2f}"),
        ("Lab Test Charges", f"{lab:.2f}"),
        ("Room / Admission Charges", f"{room:.2f}")
    ]

    for item, price in items:
        p.drawString(50, y, item)
        p.drawRightString(width - 50, y, price)
        y -= 25

    p.line(50, y, width - 50, y)
    y -= 30

    # Total
    p.setFont("Helvetica-Bold", 16)
    p.drawString(50, y, "GRAND TOTAL")
    p.drawRightString(width - 50, y, f"${total:.2f}")

    # Footer
    p.setFont("Helvetica-Oblique", 10)
    p.drawCentredString(width/2, 50, "This is a computer-generated invoice and does not require a signature.")

    p.showPage()
    p.save()
    return filename
