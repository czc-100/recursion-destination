from flask import Blueprint, request, send_file, abort
from sqlalchemy.orm import Session
from models import Invoice
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

pdf_generator = Blueprint('pdf_generator', __name__)

@pdf_generator.route('/generate_invoice/<int:invoice_id>', methods=['GET'])
def generate_invoice(invoice_id: int):
    session: Session = request.app.db_session
    invoice = session.query(Invoice).filter(Invoice.id == invoice_id).first()
    
    if not invoice:
        abort(404, description="Invoice not found")

    pdf_buffer = BytesIO()
    c = canvas.Canvas(pdf_buffer, pagesize=letter)
    c.drawString(100, 750, f"Invoice ID: {invoice.id}")
    c.drawString(100, 735, f"Customer Name: {invoice.customer_name}")
    c.drawString(100, 720, f"Total Amount: ${invoice.total_amount:.2f}")
    c.showPage()
    c.save()
    pdf_buffer.seek(0)

    return send_file(pdf_buffer, as_attachment=True, download_name=f'invoice_{invoice.id}.pdf', mimetype='application/pdf')