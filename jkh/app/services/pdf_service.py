
from reportlab.pdfgen import canvas

def generate_invoice_pdf(path, text):
    c = canvas.Canvas(path)
    c.drawString(100, 750, text)
    c.save()
